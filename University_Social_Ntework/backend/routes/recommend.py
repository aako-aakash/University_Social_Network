from flask import Blueprint, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..models import User, Post, Group
from ..ml.recommend import vectorize_profile, cosine_sim
from collections import Counter

bp = Blueprint('recommend', __name__, url_prefix='/api/recommend')

@bp.get('/profile')
@jwt_required()
def profile_recs():
    user_id = get_jwt_identity()
    user = User.query.get_or_404(user_id)
    uvec = vectorize_profile(user)

    # Friend suggestions: naive: users with similar profile
    candidates = User.query.filter(User.id != user_id).limit(200).all()
    scored = []
    for c in candidates:
        score = cosine_sim(uvec, vectorize_profile(c))
        if score > 0:
            scored.append({"id": c.id, "name": c.name, "score": float(score)})
    scored.sort(key=lambda x: x["score"], reverse=True)
    return jsonify({"friends": scored[:10]}), 200

@bp.get('/groups')
@jwt_required()
def group_recs():
    user_id = get_jwt_identity()
    user = User.query.get_or_404(user_id)
    uvec = vectorize_profile(user)
    groups = Group.query.limit(200).all()
    scored = []
    for g in groups:
        # simple vector for group (name + description)
        bag = Counter()
        for tok in ((g.name or "") + " " + (g.description or "")).lower().split():
            bag[tok] += 1
        score = cosine_sim(uvec, bag)
        if score > 0:
            scored.append({"id": g.id, "name": g.name, "score": float(score)})
    scored.sort(key=lambda x: x["score"], reverse=True)
    return jsonify({"groups": scored[:10]}), 200
