from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from ..db import db
from ..models import User

bp = Blueprint('auth', __name__, url_prefix='/api/auth')

@bp.post('/register')
def register():
    data = request.get_json() or {}
    name = data.get('name'); email = data.get('email'); password = data.get('password')
    if not all([name, email, password]):
        return jsonify({"error": "Missing fields"}), 400
    if User.query.filter_by(email=email).first():
        return jsonify({"error": "Email already used"}), 400
    u = User(name=name, email=email)
    u.set_password(password)
    db.session.add(u); db.session.commit()
    token = create_access_token(identity=u.id)
    return jsonify({"token": token, "user": {"id": u.id, "name": u.name, "email": u.email}})

@bp.post('/login')
def login():
    data = request.get_json() or {}
    email = data.get('email'); password = data.get('password')
    u = User.query.filter_by(email=email).first()
    if not u or not u.verify_password(password):
        return jsonify({"error": "Invalid credentials"}), 401
    token = create_access_token(identity=u.id)
    return jsonify({"token": token, "user": {"id": u.id, "name": u.name, "email": u.email}})