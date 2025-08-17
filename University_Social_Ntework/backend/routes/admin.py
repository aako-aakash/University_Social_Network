from flask import Blueprint, jsonify
from ..models import User, Post
from ..db import db

bp = Blueprint('admin', __name__, url_prefix='/api/admin')

# NOTE: This example endpoint is unprotected for brevity. In production protect it.
@bp.get('/stats')
def stats():
    user_count = User.query.count()
    post_count = Post.query.count()
    recent_posts = Post.query.order_by(Post.created_at.desc()).limit(10).all()
    recent = [{"id": p.id, "user_id": p.user_id, "content": p.content[:120], "created_at": p.created_at.isoformat()} for p in recent_posts]
    return jsonify({
        "users": user_count,
        "posts": post_count,
        "recent_posts": recent
    }), 200
