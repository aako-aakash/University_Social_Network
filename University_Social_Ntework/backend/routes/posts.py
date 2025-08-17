from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from ..db import db
from ..models import User, Post, Comment
from ..ml.spam_model import is_spam

bp = Blueprint('posts', __name__, url_prefix='/api')

@bp.get('/feed')
@jwt_required()
def feed():
    posts = Post.query.order_by(Post.created_at.desc()).limit(50).all()
    result = []
    for p in posts:
        author = p.author
        result.append({
            "id": p.id,
            "author": {"id": author.id, "name": author.name},
            "content": p.content,
            "is_spam": bool(p.is_spam),
            "created_at": p.created_at.isoformat()
        })
    return jsonify(result), 200

@bp.post('/posts')
@jwt_required()
def create_post():
    user_id = get_jwt_identity()
    data = request.get_json() or {}
    content = data.get('content', '').strip()
    if not content:
        return jsonify({"error": "Content required"}), 400

    spam_flag = is_spam(content)
    post = Post(user_id=user_id, content=content, is_spam=bool(spam_flag))
    db.session.add(post)
    db.session.commit()

    return jsonify({
        "id": post.id,
        "user_id": post.user_id,
        "content": post.content,
        "is_spam": post.is_spam,
        "created_at": post.created_at.isoformat()
    }), 201

@bp.get('/posts/<int:post_id>')
@jwt_required()
def get_post(post_id):
    p = Post.query.get_or_404(post_id)
    return jsonify({
        "id": p.id,
        "author": {"id": p.author.id, "name": p.author.name},
        "content": p.content,
        "is_spam": p.is_spam,
        "created_at": p.created_at.isoformat()
    }), 200

@bp.post('/posts/<int:post_id>/comments')
@jwt_required()
def add_comment(post_id):
    user_id = get_jwt_identity()
    data = request.get_json() or {}
    content = data.get('content', '').strip()
    if not content:
        return jsonify({"error": "Comment content required"}), 400
    # ensure post exists
    post = Post.query.get_or_404(post_id)
    comment = Comment(post_id=post.id, user_id=user_id, content=content)
    db.session.add(comment)
    db.session.commit()
    return jsonify({
        "id": comment.id,
        "post_id": comment.post_id,
        "user_id": comment.user_id,
        "content": comment.content,
        "created_at": comment.created_at.isoformat()
    }), 201

@bp.get('/posts/<int:post_id>/comments')
@jwt_required()
def list_comments(post_id):
    Post.query.get_or_404(post_id)
    comments = Comment.query.filter_by(post_id=post_id).order_by(Comment.created_at.asc()).all()
    return jsonify([{
        "id": c.id,
        "post_id": c.post_id,
        "user_id": c.user_id,
        "content": c.content,
        "created_at": c.created_at.isoformat()
    } for c in comments]), 200
