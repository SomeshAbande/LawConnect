"""Client portal routes for LawConnect."""

from flask import Blueprint, render_template

client_bp = Blueprint("client", __name__, url_prefix="/client")


@client_bp.route("/login")
def login():
    """Render the client OTP login page."""
    return render_template("client/ClientLogin.html")


@client_bp.route("/dashboard")
def dashboard():
    """Render the client dashboard."""
    return render_template("client/ClientDashboard.html")


@client_bp.route("/cases")
def cases():
    """Render the client cases list page."""
    return render_template("client/Client-MyCases.html")


@client_bp.route("/cases/<case_id>")
def case_details(case_id):
    """Render the case details page for a given case ID."""
    return render_template("client/Client-CaseDetails.html", case_id=case_id)


@client_bp.route("/documents")
def documents():
    """Render the client documents list page."""
    return render_template("client/Client-Document.html")


@client_bp.route("/documents/preview/<document_id>")
def document_preview(document_id):
    """Render the client document preview page for a given document ID."""
    return render_template("client/Client-DocumentPreview.html", document_id=document_id)


@client_bp.route("/documents/upload")
def upload_document():
    """Render the client document upload page."""
    return render_template("client/Client-UploadDocument.html")


@client_bp.route("/appointments")
def appointments():
    """Render the client appointments page."""
    return render_template("client/Client-Appointments.html")


@client_bp.route("/messages")
def messages():
    """Render the client messaging page."""
    return render_template("client/Client-Message.html")


@client_bp.route("/payments")
def payments():
    """Render the client payments and invoices page."""
    return render_template("client/Client-Payments.html")
