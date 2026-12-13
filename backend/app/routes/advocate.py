"""Advocate portal routes for LawConnect."""

from flask import Blueprint, render_template

advocate_bp = Blueprint("advocate", __name__, url_prefix="/advocate")


@advocate_bp.route("/dashboard")
def dashboard():
    """Render the advocate dashboard."""
    return render_template("advocate/AdvDashboard.html")


@advocate_bp.route("/clients")
def clients():
    """Render the advocate clients directory and dossier page."""
    return render_template("advocate/Adv-Clients.html")


@advocate_bp.route("/cases")
def cases():
    """Render the advocate cases workspace page."""
    return render_template("advocate/Adv-Cases.html")


@advocate_bp.route("/appointments")
def appointments():
    """Render the advocate appointments schedule page."""
    return render_template("advocate/Adv-Appointments.html")


@advocate_bp.route("/ai-features")
def ai_features():
    """Render the advocate AI Assistant features page."""
    return render_template("advocate/Adv-AIFeatures.html")
