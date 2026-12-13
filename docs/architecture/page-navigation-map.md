# LawConnect – Page Navigation Map

## 1. Overview & Current State

In Phase 2, modular Flask Blueprints (`public_bp`, `client_bp`, `advocate_bp`) have been implemented and registered in `backend/app/__init__.py`, connecting all **21 existing HTML pages** across `frontend/public/`, `frontend/client/`, and `frontend/advocate/` using Jinja2 `url_for()`.

- **Connected:** All cross-page navigation links, sidebars, back-navigation links, and primary portal transitions between existing pages now resolve via Flask routes.
- **Preserved Placeholders (`href="#"`):** Links pointing to pages that do **not** exist in the repository (`Privacy Policy`, `Terms of Service`, `Disclaimer`, `Sitemap`, `Case Studies`, `Client Profile`, `Advocate Inquiries / Documents / Payments / Reports / Profile / Settings`) intentionally remain `href="#"`, as routes for nonexistent HTML files were not created.

> **Legend:** Solid nodes represent **existing HTML files** served by Flask routes. Dashed nodes (`[Missing]`) represent unimplemented targets where no HTML file exists yet.

---

## 2. High-Level Navigation Diagram

```mermaid
flowchart TD
    %% Public Website
    subgraph PUB["Public Website (frontend/public/)"]
        Home["Home.html"]
        About["About.html"]
        Services["Services.html"]
        Resources["Resourses.html"]
        FAQ["FAQ.html"]
        Contact["ContactUs.html"]
        LegalPages["[Missing] Privacy / Terms / Disclaimer / Sitemap"]
    end

    Home <--> About
    Home <--> Services
    Home <--> Resources
    Home <--> FAQ
    Home <--> Contact
    Home --> LegalPages

    %% Auth Entry
    Home -. "Proposed Portal Entry" .-> ClientLogin["ClientLogin.html"]
    Home -. "Proposed Advocate Entry" .-> AdvLogin["[Missing] Advocate Login"]

    %% Client Portal
    subgraph CLI["Client Portal (frontend/client/)"]
        ClientLogin --> ClientDash["ClientDashboard.html"]
        ClientDash <--> MyCases["Client-MyCases.html"]
        MyCases --> CaseDetails["Client-CaseDetails.html"]
        ClientDash --> CaseDetails
        ClientDash <--> Docs["Client-Document.html"]
        Docs --> DocPreview["Client-DocumentPreview.html"]
        Docs --> DocUpload["Client-UploadDocument.html"]
        ClientDash --> DocUpload
        CaseDetails --> DocUpload
        ClientDash <--> ClientAppt["Client-Appointments.html"]
        ClientDash <--> ClientMsg["Client-Message.html"]
        CaseDetails --> ClientMsg
        DocPreview --> ClientMsg
        ClientAppt --> ClientMsg
        ClientMsg --> DocUpload
        ClientMsg --> CaseDetails
        ClientDash -. "Missing Sidebar Link" .-> Payments["Client-Payments.html"]
        ClientDash -. "Referenced in Sidebar" .-> ClientProfile["[Missing] Client Profile"]
    end

    ClientDash -. "Logout" .-> ClientLogin

    %% Advocate Portal
    subgraph ADV["Advocate Portal (frontend/advocate/)"]
        AdvLogin -.-> AdvDash["AdvDashboard.html"]
        AdvDash <--> AdvClients["Adv-Clients.html"]
        AdvDash <--> AdvCases["Adv-Cases.html"]
        AdvDash <--> AdvAppts["Adv-Appointments.html"]
        AdvDash <--> AdvAI["Adv-AIFeatures.html"]
        AdvClients --> AdvCases
        AdvClients --> AdvAppts
        AdvAppts --> AdvClients
        AdvDash -. "Referenced in Sidebar" .-> AdvMissing["[Missing] Inquiries / Documents / Payments / Reports / Settings / Profile"]
    end

    AdvDash -. "Logout" .-> AdvLogin
```

---

## 3. Section-by-Section Navigation Mapping

### 3.1 Public Website (`frontend/public/`)

Every public page shares a 6-item top navigation bar: `Home`, `About`, `Services`, `Resources`, `FAQ`, `Contact`.

| Source Page | UI Element / Trigger | Expected Target | Current Status |
|---|---|---|---|
| All 6 Public Pages | Brand Logo (`Adv. Ashutosh Vasantrao Minde`) | `Home.html` (`/`) | **Connected** (`public.home` on `Home.html` & `ContactUs.html`; `<div>` on others) |
| All 6 Public Pages | Top Nav: `Home` | `Home.html` (`/`) | **Connected** (`url_for('public.home')`) |
| All 6 Public Pages | Top Nav: `About` | `About.html` (`/about`) | **Connected** (`url_for('public.about')`) |
| All 6 Public Pages | Top Nav: `Services` | `Services.html` (`/services`) | **Connected** (`url_for('public.services')`) |
| All 6 Public Pages | Top Nav: `Resources` | `Resourses.html` (`/resources`) | **Connected** (`url_for('public.resources')`) |
| All 6 Public Pages | Top Nav: `FAQ` | `FAQ.html` (`/faq`) | **Connected** (`url_for('public.faq')`) |
| All 6 Public Pages | Top Nav: `Contact` | `ContactUs.html` (`/contact`) | **Connected** (`url_for('public.contact')`) |
| `Home.html` | Header `chat` button & Hero `Request a consultation` | `ContactUs.html` (`/contact`) | **Connected** (`url_for('public.contact')`) |
| `Home.html` | Hero: `View Case History` | `ClientLogin.html` (`/client/login`) | **Connected** (`url_for('client.login')`) |
| `Home.html` | `View All Services` / 4x `LEARN MORE` | `Services.html` (`/services`) | **Connected** (`url_for('public.services')`) |
| `Home.html` | 3x `Read Article` | `Resourses.html` (`/resources`) | **Connected** (`url_for('public.resources')`) |
| `Home.html` | Footer Quick Links (`Our Story`, `Practice Areas`, `Insights`, `Contact`) | `About.html`, `Services.html`, `Resourses.html`, `ContactUs.html` | **Connected** (`url_for(...)`) |
| `About.html` | `Request a consultation` button | `ContactUs.html` (`/contact`) | **Connected** (`url_for('public.contact')`) |
| `Services.html` | 6x `Request this service` buttons & `Schedule a Consultation` | `ContactUs.html` (`/contact`) | **Connected** (`url_for('public.contact')`) |
| `Services.html` | Footer (`Home`, `About Chambers`, `Services`) | `Home.html`, `About.html`, `Services.html` | **Connected** (`url_for(...)`) |
| `Resourses.html` | `Request Consultation` & Footer `Contact` | `ContactUs.html` (`/contact`) | **Connected** (`url_for('public.contact')`) |
| `FAQ.html` | Sidebar links (`Stamp Duty`, `Registration`, `General`) | `#stamp-duty`, `#registration`, `#general` | **Working** in-page anchors |
| `FAQ.html` | 4x `Request a consultation` / `Schedule Legal Audit` | `ContactUs.html` (`/contact`) | **Connected** (`url_for('public.contact')`) |
| `ContactUs.html` | Footer `Practice Areas` & `Resources` | `Services.html`, `Resourses.html` | **Connected** (`url_for(...)`) |
| `ContactUs.html` | `Call Chambers Now` | `tel:+912212345678` | Existing `tel:` link (phone mismatch noted in `known-issues.md`) |
| `ContactUs.html` | `Connect on WhatsApp` | WhatsApp URL (`https://wa.me/...`) | Placeholder `href="#"` |
| `ContactUs.html` | `Get Directions` | `https://maps.google.com` | **Working** external link (`target="_blank"`) |
| All 6 Public Pages | Footer Legal Links (`Privacy Policy`, `Terms of Service`, `Disclaimer`, `Sitemap`) | Dedicated legal pages or modals | Placeholder `href="#"` (pages do not exist) |

---

### 3.2 Client Portal (`frontend/client/`)

#### Entry & Authentication Flow
1. Visitor navigates from Public Website -> `ClientLogin.html`.
2. Client submits Registered Phone Number -> receives & verifies OTP (**OTP verification step is currently missing in `ClientLogin.html`**).
3. On successful verification -> redirects to `ClientDashboard.html`.
4. Clicking `Logout` on any client page -> clears session and redirects to `ClientLogin.html`.

#### Persistent Sidebar Navigation (Across Authenticated Client Pages)

| Sidebar Item | Expected Target Page | Present in Sidebar? | Current Status |
|---|---|---|---|
| `Home` | `ClientDashboard.html` (`/client/dashboard`) | Yes (all 9 pages) | **Connected** (`url_for('client.dashboard')`) |
| `My Cases` | `Client-MyCases.html` (`/client/cases`) | Yes (all 9 pages) | **Connected** (`url_for('client.cases')`) |
| `Documents` | `Client-Document.html` (`/client/documents`) | Yes (all 9 pages) | **Connected** (`url_for('client.documents')`) |
| `Appointments` | `Client-Appointments.html` (`/client/appointments`) | Yes (all 9 pages) | **Connected** (`url_for('client.appointments')`) |
| `Messages` | `Client-Message.html` (`/client/messages`) | Yes (all 9 pages) | **Connected** (`url_for('client.messages')`) |
| `Payments` | `Client-Payments.html` (`/client/payments`) | Yes (added to all 9 pages) | **Connected** (`url_for('client.payments')`, active on `Client-Payments.html`) |
| `Profile` | Client Profile page | Yes (all 9 pages) | Placeholder `href="#"` (target page does not exist) |
| `Logout` | `ClientLogin.html` (`/client/login`) | Yes (all 9 pages) | **Connected** (`url_for('client.login')`) |

#### In-Page Workflow Navigation (Client Portal)

| Source Page | Interactive Element | Expected Target | Current Status |
|---|---|---|---|
| `ClientLogin.html` | Header Brand & `Send OTP` submit | `Home.html` (`/`) & `ClientDashboard.html` (`/client/dashboard`) | **Connected** (mock OTP redirects to `client.dashboard`) |
| `ClientDashboard.html` | `View Case` (2x), `Upload Documents` (2x), `View Appointment`, `Contact Office`, `Pending Payment` card | `Client-CaseDetails.html`, `Client-UploadDocument.html`, `Client-Appointments.html`, `Client-Message.html`, `Client-Payments.html` | **Connected** (`url_for(...)`) |
| `Client-MyCases.html` | `View Case` (P-204, P-205, P-206) & `Need Help? Contact Office` | `Client-CaseDetails.html` (`/client/cases/<case_id>`) & `Client-Message.html` | **Connected** (`url_for(...)`) |
| `Client-CaseDetails.html` | `Back to My Cases`, `Upload Documents`, `Message Office` | `Client-MyCases.html`, `Client-UploadDocument.html`, `Client-Message.html` | **Connected** (`url_for(...)`) |
| `Client-Document.html` | `Upload Document` / `Upload Index II` / `Upload` / `Replace` / `Upload if needed` | `Client-UploadDocument.html` (`/client/documents/upload`) | **Connected** (`url_for('client.upload_document')`) |
| `Client-Document.html` | `View` (6x), `View Draft`, `Details` | `Client-DocumentPreview.html` (`/client/documents/preview/<document_id>`) | **Connected** (`url_for('client.document_preview', ...)`) |
| `Client-DocumentPreview.html` | `Back to Documents`, `Upload New Version`, `Need clarification? Message Office` | `Client-Document.html`, `Client-UploadDocument.html`, `Client-Message.html` | **Connected** (`url_for(...)`) |
| `Client-UploadDocument.html` | `Back to Documents` & `Done` | `Client-Document.html` (`/client/documents`) | **Connected** (`url_for('client.documents')`) |
| `Client-Appointments.html` | `Message Office Regarding this Consultation` & `Chamber Desk` | `Client-Message.html` (`/client/messages`) | **Connected** (`url_for('client.messages')`) |
| `Client-Appointments.html` | `Call Office` | `tel:+912025534100` | **Working** `tel:` link |
| `Client-Message.html` | `Upload Document to Case Vault →`, `Open Case Details & Vault`, `Get Directions` | `Client-UploadDocument.html`, `Client-CaseDetails.html`, `ContactUs.html` | **Connected** (`url_for(...)`) |
| `Client-Message.html` | `Call Office (+91 20 2553 4100)` | `tel:+912025534100` | **Working** `tel:` link |

---

### 3.3 Advocate Portal (`frontend/advocate/`)

#### Sidebar Divergence Between `AdvDashboard.html` and `Adv-*.html`

| Sidebar Item | `AdvDashboard.html` | `Adv-Clients.html` | `Adv-Cases.html` | `Adv-Appointments.html` | `Adv-AIFeatures.html` | Target Page Status |
|---|---|---|---|---|---|---|
| `Dashboard` / `Home` | Yes (`Dashboard`) | Yes (`Home`) | Yes (`Home`) | Yes (`Home`) | Yes (`Home`) | **Connected** (`url_for('advocate.dashboard')`) |
| `Inquiries` | Yes (badge `8`) | No | No | No | No | Placeholder `href="#"` (**Missing Page**) |
| `Clients` | Yes | Yes (badge `18`) | Yes | Yes | Yes (badge `18`) | **Connected** (`url_for('advocate.clients')`) |
| `Cases` | Yes (`24 active`) | Yes | Yes | Yes | Yes (badge `24`) | **Connected** (`url_for('advocate.cases')`) |
| `Documents` | Yes (badge `14`) | No | No | No | No | Placeholder `href="#"` (**Missing Page**) |
| `Appointments` | Yes (`5 today`) | Yes | Yes | Yes | Yes (`3 today`) | **Connected** (`url_for('advocate.appointments')`) |
| `AI Assistant` | Yes (`3 reviews`) | Yes | Yes | Yes | Yes | **Connected** (`url_for('advocate.ai_features')`) |
| `Payments` | Yes | No | No | No | No | Placeholder `href="#"` (**Missing Page**) |
| `Reports` | Yes | No | No | No | No | Placeholder `href="#"` (**Missing Page**) |
| `Profile` / `Chamber Profile` | Yes (`Profile`) | Yes (`Profile`) | Yes (`Profile`) | Yes (`Profile`) | Yes (`Chamber Profile`) | Placeholder `href="#"` (**Missing Page**) |
| `Settings` / `Chamber Settings` | Yes (`Settings`) | Yes (`Settings`) | Yes (`Settings`) | Yes (`Settings`) | Yes (`Chamber Settings`) | Placeholder `href="#"` (**Missing Page**) |
| `Logout` | Yes | Yes | Yes | Yes (`<button>`) | Yes | **Connected** to `url_for('public.home')` (no Advocate Login page yet) |

#### In-Page Workflow Navigation (Advocate Portal)

| Source Page | Interactive Element | Expected Target | Current Status |
|---|---|---|---|
| `AdvDashboard.html` | `Document Review` (`Review`), `Missing Documents` (`View`), `New Case`, `Upload Document` | `Adv-Cases.html` (`/advocate/cases`) | **Connected** (`url_for('advocate.cases')`) |
| `AdvDashboard.html` | `AI Draft Review` (`Review`) | `Adv-AIFeatures.html` (`/advocate/ai-features`) | **Connected** (`url_for('advocate.ai_features')`) |
| `AdvDashboard.html` | `New Inquiry` (`View` & Quick Action), `New Client` | `Adv-Clients.html` (`/advocate/clients`) | **Connected** (`url_for('advocate.clients')`) |
| `AdvDashboard.html` | Today's Appointments -> `View` (3x) | `Adv-Appointments.html` (`/advocate/appointments`) | **Connected** (`url_for('advocate.appointments')`) |
| `Adv-Clients.html` | `Message` action button | `#messages-section` | **Working** in-page anchor |
| `Adv-Clients.html` | `+ New Client`, `+ New Case`, `Conflict Check` | Opens respective in-page modal | **Working** modal triggers |
| `Adv-Clients.html` | `Open Case` (2x), `Schedule Appointment` / `View Appointment` | `Adv-Cases.html`, `Adv-Appointments.html` | **Connected** (`url_for(...)`) |
| `Adv-Cases.html` | `+ New Case` | Opens `#new-case-modal` | **Working** modal trigger |
| `Adv-Cases.html` | Toolbar & in-page workspace buttons | In-page case workspace actions | Static UI (Phase 3+) |
| `Adv-Appointments.html` | `+ New Appointment` & `Message Client` | `#new-appointment-modal` & `Adv-Clients.html` | **Connected** (`url_for('advocate.clients')`) & modal |
| `Adv-AIFeatures.html` | 6 AI tool cards (`Analyze Document`, `Generate Draft`, `Create Checklist`, `Summarize Case`, `Translate`, `Ask Legal Information`) | Switches active tool panel (`switchTab()`) | **Working** tab switcher |
| `Adv-AIFeatures.html` | `Select from Case Files` & `Back to Assistant` | `Adv-Cases.html` & `AdvDashboard.html` | **Connected** (`url_for(...)`) |

---

## 4. Implemented Flask Route Architecture (Phase 2)

- **Public Blueprint (`public_bp`, `/`):** `public.home` (`/`), `public.about` (`/about`), `public.services` (`/services`), `public.resources` (`/resources`), `public.faq` (`/faq`), `public.contact` (`/contact`).
- **Client Blueprint (`client_bp`, `/client`):** `client.login` (`/client/login`), `client.dashboard` (`/client/dashboard`), `client.cases` (`/client/cases`), `client.case_details` (`/client/cases/<case_id>`), `client.documents` (`/client/documents`), `client.document_preview` (`/client/documents/preview/<document_id>`), `client.upload_document` (`/client/documents/upload`), `client.appointments` (`/client/appointments`), `client.messages` (`/client/messages`), `client.payments` (`/client/payments`).
- **Advocate Blueprint (`advocate_bp`, `/advocate`):** `advocate.dashboard` (`/advocate/dashboard`), `advocate.clients` (`/advocate/clients`), `advocate.cases` (`/advocate/cases`), `advocate.appointments` (`/advocate/appointments`), `advocate.ai_features` (`/advocate/ai-features`).
- **Static Assets (`/assets`):** Serves `frontend/assets/` via Flask `static_folder` (`url_for('static', filename=...)`).
