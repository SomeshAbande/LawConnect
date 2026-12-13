"""Blueprint registration for LawConnect routes."""

from app.routes.advocate import advocate_bp
from app.routes.client import client_bp
from app.routes.public import public_bp


def register_blueprints(app):
    """Register all modular route blueprints with the Flask application."""
    app.register_blueprint(public_bp)
    app.register_blueprint(client_bp)
    app.register_blueprint(advocate_bp)
