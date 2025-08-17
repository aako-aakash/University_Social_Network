from flask import Flask
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from .config import Config
from .db import db
import os

def create_app():
    app = Flask(__name__, instance_relative_config=False)
    app.config.from_object(Config)
    CORS(app, origins=app.config.get("CORS_ORIGINS", "*"))
    db.init_app(app)
    jwt = JWTManager(app)

    # register blueprints
    from .routes.auth import bp as auth_bp
    from .routes.posts import bp as posts_bp
    from .routes.recommend import bp as recommend_bp
    from .routes.admin import bp as admin_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(posts_bp)
    app.register_blueprint(recommend_bp)
    app.register_blueprint(admin_bp)

    @app.route("/")
    def index():
        return {"status": "ok", "app": "ai-university-social backend"}

    return app

if __name__ == "__main__":
    app = create_app()
    # create tables if not present (development convenience)
    with app.app_context():
        db.create_all()
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)
