import os
from flask import Flask

from app.services.db import init_db


def create_app() -> Flask:
    app = Flask(__name__)
    app.config["SECRET_KEY"] = os.environ.get("FLASK_SECRET_KEY", "dev-secret-change-me")
    app.config["DATABASE"] = os.path.join(app.instance_path, "career_advisor.db")

    os.makedirs(app.instance_path, exist_ok=True)
    init_db(app.config["DATABASE"])

    from app.controllers.routes import advisor_bp

    app.register_blueprint(advisor_bp)
    return app
