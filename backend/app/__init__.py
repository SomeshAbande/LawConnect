"""Flask application factory for LawConnect."""

import os
from pathlib import Path

from dotenv import load_dotenv
from flask import Flask


def create_app():
    """Create and configure the LawConnect Flask application."""
    base_dir = Path(__file__).resolve().parent.parent.parent
    load_dotenv(base_dir / ".env")

    template_dir = base_dir / "frontend"
    static_dir = base_dir / "frontend" / "assets"

    app = Flask(
        __name__,
        template_folder=str(template_dir),
        static_folder=str(static_dir),
        static_url_path="/assets",
    )
    app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "lawconnect-dev-secret-key")

    from app.routes import register_blueprints

    register_blueprints(app)
    return app
