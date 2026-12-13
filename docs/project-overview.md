# LawConnect – Project Overview

## 1. Introduction

**LawConnect** is an AI-powered legal assistance and practice management platform designed primarily for **property law advocates and their clients in India** (with domain workflows tailored to Maharashtra property law, revenue records such as 7/12 extracts and Property Cards, Sub-Registrar title searches, RERA compliance, and civil court matters).

The platform centralizes client intake, case tracking, legal document management, appointment scheduling, client-advocate communication, billing visibility, and AI-assisted legal workflows within a unified digital chambers workspace.

> **Important Governance Principle:** AI-generated outputs (document analyses, legal drafts, case summaries, checklists, translations, and legal information responses) are strictly assistive. Every AI-generated legal output **must be reviewed and approved by an advocate** before being treated as final work or shared as formal legal advice.

---

## 2. Problem Statement & Objectives

Managing property law matters involves extensive verification of historical land records, multi-party deeds, statutory compliance checks, and repeated coordination between clients and advocates. Traditional workflows rely on fragmented phone calls, physical folders, and manual drafting.

**Project Objectives:**
- Provide an accessible, Bar Council of India (Rule 36) compliant public informational website for legal chambers.
- Offer a secure **Client Portal** for tracking case progress, viewing/uploading requested documents, managing appointments, messaging the advocate's office, and settling fee invoices.
- Provide an organized **Advocate Portal** for managing clients, case dossiers, schedules, and chamber tasks.
- Integrate **AI and Retrieval-Augmented Generation (RAG)** tools to accelerate routine legal document analysis, drafting, checklist creation, case summarization, OCR, and English–Marathi legal translation under human-in-the-loop advocate review.

---

## 3. User Roles & Platform Sections

| User Role | Portal / Section | Primary Responsibilities & Access |
|---|---|---|
| **Public Visitor** | Public Website (`frontend/public/`) | Browse chamber information, practice areas, property law resources, FAQs, and submit consultation inquiries without logging in. |
| **Client** | Client Portal (`frontend/client/`) | Log in (OTP-based UI), monitor active case milestones, upload requested documents, preview verified records/drafts, manage appointments, message the advocate's office, and view/pay fee invoices. |
| **Advocate** | Advocate Portal (`frontend/advocate/`) | Monitor daily priorities, manage client directory and conflict checks, oversee case dossiers and stage progression, manage consultations, and use AI-powered legal assistance tools with mandatory review. |

---

## 4. Technology Stack

| Layer | Technology | Status in Repository |
|---|---|---|
| **Frontend** | HTML5, CSS3, Tailwind CSS (currently via CDN), Vanilla JavaScript | **Existing** (21 static HTML pages in `frontend/`; `frontend/assets/` folders are currently empty) |
| **Backend** | Python 3, Flask, Jinja2 | **Scaffolded** (`backend/run.py`, `backend/app/__init__.py`, `backend/app/routes/__init__.py` are empty 0-byte files; Flask & Jinja2 installed in `.venv`) |
| **Database** | To be finalized | **Planned** (not yet selected or implemented) |
| **AI & RAG** | Python AI libraries, LLMs, Embedding Models, Vector Database, OCR | **Planned** (`backend/app/ai_models/` and `backend/app/rag/` directories exist as empty placeholders) |

---

## 5. Existing vs. Planned Features

### 5.1 Current Status (Frontend Static Prototypes)

All 21 existing HTML files in `frontend/` are standalone UI prototypes with inline Tailwind configuration, embedded CSS, and minimal client-side JavaScript (mostly modal toggles, tab switches, or simulated `alert()` actions). No backend routes, database persistence, authentication sessions, or AI APIs are connected yet.

| Section | Existing UI Pages (Count) | Current Capabilities (Static UI Only) |
|---|---|---|
| **Public Website** | `Home.html`, `About.html`, `Services.html`, `Resourses.html`, `FAQ.html`, `ContactUs.html` (6) | Chamber overview, advocate profile, service showcase, legal knowledge base layout, interactive FAQ accordion + scroll-spy sidebar, inquiry/contact form UI. |
| **Client Portal** | `ClientLogin.html`, `ClientDashboard.html`, `Client-MyCases.html`, `Client-CaseDetails.html`, `Client-Document.html`, `Client-DocumentPreview.html`, `Client-UploadDocument.html`, `Client-Appointments.html`, `Client-Message.html`, `Client-Payments.html` (10) | OTP phone input UI, dashboard overview & progress stepper, case list & detailed timeline UI, categorized document cards, simulated Sale Deed preview, upload dropzone UI, appointment tabs & request modal, messaging thread UI, invoice & mock checkout UI. |
| **Advocate Portal** | `AdvDashboard.html`, `Adv-Clients.html`, `Adv-Cases.html`, `Adv-Appointments.html`, `Adv-AIFeatures.html` (5) | Practice overview dashboard, master-detail client folder with New Client/New Case/Conflict Check modals, master-detail case workspace with stage stepper & New Case modal, appointment schedule & New Appointment modal, 6-tab AI Assistant workspace UI. |

### 5.2 Planned Backend & AI Features

| Feature Area | Planned Capability | Current Status |
|---|---|---|
| **Authentication & RBAC** | OTP/session login for Clients and secure authentication for Advocates; role-based route protection. | **Planned** (Client login UI exists without OTP verification; Advocate login page does not exist yet). |
| **Practice Management APIs** | CRUD operations for clients, conflict checks, cases, stage updates, appointments, messages, and invoices/payments. | **Planned** (Backend routes, models, and services not yet implemented). |
| **Document Vault & Upload** | Secure file upload to `uploads/`, validation, storage hashing, dynamic PDF/image preview, and version replacement. | **Planned** (`uploads/` directory exists; upload/preview pages are static UI). |
| **AI Document Analysis** | Extract key entities (owner, survey no., area, dates) and flag missing pages/signatures/anomalies. | **Planned** (UI panel exists in `Adv-AIFeatures.html`). |
| **AI Legal Draft Generation** | Generate initial property law drafts (Sale Deed, Gift Deed, Lease, etc.) using case details + RAG templates. | **Planned** (UI panel exists in `Adv-AIFeatures.html`). |
| **AI Case Summarization** | Summarize case progress, received vs. pending documents, and next actions. | **Planned** (UI panel exists in `Adv-AIFeatures.html`). |
| **AI Checklist Generation** | Generate matter-specific Maharashtra property document checklists. | **Planned** (UI panel exists in `Adv-AIFeatures.html`). |
| **OCR for Scanned Documents** | Optical Character Recognition for scanned PDFs/images (e.g., 7/12 extracts, Property Cards, old deeds). | **Planned** (Backend/AI pipeline planned; no dedicated OCR UI trigger exists yet). |
| **English–Marathi Translation** | Bidirectional legal translation preserving Maharashtra revenue and property law terminology. | **Planned** (UI panel exists in `Adv-AIFeatures.html`). |
| **General Legal Information Assistant** | RAG-backed Q&A over statutory provisions (MLRC 1966, Registration Act 1908, RERA, etc.). | **Planned** (UI panel exists in `Adv-AIFeatures.html`). |

---

## 6. Repository Structure

```text
LawConnect/
├── frontend/
│   ├── public/       # 6 public informational HTML pages
│   ├── client/       # 10 client portal HTML pages
│   ├── advocate/     # 5 advocate portal HTML pages
│   └── assets/       # css/, icons/, images/, js/ (currently empty)
├── backend/
│   ├── app/
│   │   ├── ai_models/
│   │   ├── models/
│   │   ├── rag/
│   │   ├── routes/   # __init__.py (empty)
│   │   ├── services/
│   │   └── utils/
│   └── run.py        # Empty placeholder
├── data/             # Empty (intended for processed documents & RAG data)
├── uploads/          # Empty (intended for runtime document uploads)
├── docs/             # Technical, audit, and architecture documentation
└── .venv/            # Python virtual environment (Flask 3.1.3, Jinja2 3.1.6)
```

---

## 7. Current Development Stage

- **Current Phase:** Frontend Audit & Architecture Planning (Analysis-Only).
- **Next Steps (Pending Approval):** Resolve frontend navigation/consistency issues, convert static HTML pages into modular Jinja2 templates with shared assets, finalize database schema, and implement Flask routes and AI/RAG services incrementally.
