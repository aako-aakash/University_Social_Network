from flask import Blueprint, request, jsonify
from ..ml.chatbot import reply

bp = Blueprint('chatbot', __name__, url_prefix='/api/chatbot')

@bp.post('/ask')
def ask():
    data = request.get_json() or {}
    q = data.get('q', '')
    return jsonify({"reply": reply(q)}), 200
