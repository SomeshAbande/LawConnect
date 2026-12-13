"""Public website routes for LawConnect."""

from flask import Blueprint, render_template

public_bp = Blueprint("public", __name__)


@public_bp.route("/")
def home():
    """Render the public chamber landing page."""
    return render_template("public/Home.html")


@public_bp.route("/about")
def about():
    """Render the About Chambers page."""
    return render_template("public/About.html")


@public_bp.route("/services")
def services():
    """Render the Services catalog page."""
    return render_template("public/Services.html")


@public_bp.route("/resources")
def resources():
    """Render the Legal Resources / Knowledge Base page."""
    return render_template("public/Resourses.html")


@public_bp.route("/faq")
def faq():
    """Render the Frequently Asked Questions page."""
    return render_template("public/FAQ.html")


@public_bp.route("/contact")
def contact():
    """Render the Contact Us page."""
    return render_template("public/ContactUs.html")
