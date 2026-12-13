# LawConnect – Complete Frontend Audit

**Audit Scope:** All 21 HTML files discovered across `frontend/public/` (6), `frontend/client/` (10), and `frontend/advocate/` (5).  
**Audit Type:** Read-only inspection (no HTML, CSS, JavaScript, or asset files were modified, renamed, or deleted).

> **Note on Advocate Dashboard Files:** Only **one** advocate dashboard HTML file exists in the repository (`frontend/advocate/AdvDashboard.html`). No second advocate dashboard HTML file is present in `frontend/` or anywhere else in the workspace. However, `AdvDashboard.html` has a **different sidebar structure (9 primary items)** compared to the other 4 advocate pages (`Adv-Clients.html`, `Adv-Cases.html`, `Adv-Appointments.html`, `Adv-AIFeatures.html`), which share a **5-item primary sidebar**. Both structures are documented below.

---

## 1. Complete Page Inventory

| # | Exact Filename | Folder | Page Purpose | Expected User Role | Important Navigation Links | Key Buttons & Expected Actions | Related Pages | Current Functionality Status |
|---|---|---|---|---|---|---|---|---|
| 1 | `Home.html` | `frontend/public/` | Main chamber landing page, practice areas, process steps, resource teasers, and quick contact form | Public Visitor | Top Nav (`Home`, `About`, `Services`, `Resources`, `FAQ`, `Contact`), `View All Services`, `LEARN MORE` (4x), `Read Article` (3x), Footer Quick/Legal links — **all `href="#"`** | `Request a consultation`, `View Case History`, `Schedule Appointment`, Chat/Language/Mobile Menu toggles, WhatsApp FAB — **no JS navigation/submit** | `About.html`, `Services.html`, `Resourses.html`, `ContactUs.html`, `ClientLogin.html` | **Static UI Only** (only `mousedown`/`mouseup` micro-interaction class) |
| 2 | `About.html` | `frontend/public/` | Principal advocate profile, chamber philosophy, and associate team showcase | Public Visitor | Top Nav (6 links), Footer Legal links — **all `href="#"`** | `Request a consultation` (no handler), `chat`/`language` icon spans (no handler) | `Home.html`, `Services.html`, `ContactUs.html` | **Static UI Only** (button scale micro-interaction only) |
| 3 | `Services.html` | `frontend/public/` | Maharashtra property law services catalog with category filter UI and consultation CTA | Public Visitor | Top Nav (6 links), `Schedule a Consultation`, Footer links — **all `href="#"`** | 5 filter pills (visual active toggle only; does not filter cards), 6x `Request this service` buttons (no handler) | `Home.html`, `ContactUs.html` | **Partial UI** (filter button active state & card hover icon fill only) |
| 4 | `Resourses.html` | `frontend/public/` | Legal knowledge base, category filter pills, article grid, and full sample article ("Conveyance Deed Registration Process") | Public Visitor | Top Nav (6 links), `Request Consultation`, Footer links — **all `href="#"`** | 5 category filter buttons (visual toggle only; no filtering), `Search articles...` input (no JS) | `Home.html`, `ContactUs.html` | **Partial UI** (filter button CSS toggle only; misspelled filename) |
| 5 | `FAQ.html` | `frontend/public/` | Searchable FAQ knowledge base with topic sidebar and expandable Q&A accordions | Public Visitor | Top Nav (6 links `href="#"`), Sidebar (`#stamp-duty`, `#registration`, `#general` — working anchors), 4x `Request a consultation` (`href="#"`), Footer links (`href="#"`) | 4 accordion toggles (`toggleAccordion()` — working), `Schedule Legal Audit` (no handler), Search input (no JS) | `Home.html`, `ContactUs.html` | **Partial Interactive** (accordion expand/collapse & scroll-spy work; search & CTAs static) |
| 6 | `ContactUs.html` | `frontend/public/` | Consultation inquiry form, direct contact channels, chamber hours, and office location card | Public Visitor | Top Nav (6 links `href="#"`), `Call Chambers Now` (`tel:+912212345678`), `Connect on WhatsApp` (`href="#"`), `Get Directions` (`https://maps.google.com`), Footer links (`href="#"`) | `Schedule Initial Review` (`onsubmit="event.preventDefault()"` — no feedback/submit), header `chat`/`language` buttons (no handler) | `Home.html`, `Services.html`, `FAQ.html` | **Static UI Only** (focus label color + scroll shadow JS only) |
| 7 | `ClientLogin.html` | `frontend/client/` | Passwordless phone + OTP login screen for registered clients | Client (Unauthenticated) | `Support via WhatsApp`, Footer legal links — **all `href="#"`** | `Send OTP` (triggers spinner + `alert()`, no OTP input or redirect) | `ClientDashboard.html`, `Home.html` | **Simulated UI Only** (no OTP verification step or session redirect) |
| 8 | `ClientDashboard.html` | `frontend/client/` | Client portal home showing summary metrics, active matter progress stepper, action required docs, upcoming appointment, updates, and quick actions | Client (Authenticated) | Sidebar (`Home`, `My Cases`, `Documents`, `Appointments`, `Messages`, `Profile`) — **all `href="#"`** | `toggleDrawer()` mobile sidebar (working), `Logout`, Notifications, `View Case` (2x), `Upload Documents`, `View Appointment`, `Upload Document`, `Contact Office` (no handlers) | `Client-MyCases.html`, `Client-CaseDetails.html`, `Client-UploadDocument.html`, `Client-Appointments.html`, `Client-Message.html`, `Client-Payments.html` | **Partial UI** (mobile drawer works; navigation & actions static) |
| 9 | `Client-MyCases.html` | `frontend/client/` | Searchable and filterable list of client's legal cases (`P-204`, `P-205`, `P-206`) | Client (Authenticated) | Sidebar (6 links + `Logout`), 3x `View Case`, `Need Help? Contact Office` — **all `href="#"`** | Search input (no JS), 3 filter tabs (`All (3)`, `Active (2)`, `Completed (1)` — no JS), Mobile menu button (no drawer), Notifications (no JS) | `ClientDashboard.html`, `Client-CaseDetails.html`, `Client-Message.html` | **Static UI Only** |
| 10 | `Client-CaseDetails.html` | `frontend/client/` | Detailed view for Case `P-204` with 7-step progress timeline, requested documents, case metadata, and activity log | Client (Authenticated) | Sidebar (6 links + `Logout`), `Back to My Cases` — **all `href="#"`** | `Upload Documents`, `Message Office`, Mobile menu button, Notifications — **no JS handlers** | `Client-MyCases.html`, `Client-UploadDocument.html`, `Client-Message.html` | **Static UI Only** |
| 11 | `Client-Document.html` | `frontend/client/` | Categorized document repository (`Property Documents`, `Identity Documents`, `Legal Documents & Drafts`) with case switcher | Client (Authenticated) | Sidebar (6 links + `Logout`), `Upload Document` CTA — **all `href="#"`** | Case selector `<select>` (no JS), `Upload Index II`, `View` (5x), `Upload`, `Details`, `Replace`, `View Draft`, `Upload if needed`, Notifications — **no JS handlers** | `Client-DocumentPreview.html`, `Client-UploadDocument.html`, `ClientDashboard.html` | **Static UI Only** |
| 12 | `Client-DocumentPreview.html` | `frontend/client/` | Document viewer & metadata inspection page for `Sale_Deed_Registered_Baner_2018.pdf` with advocate office note | Client (Authenticated) | Sidebar (6 links + `Logout`), `Back to Documents`, `Need clarification? Message Office` — **all `href="#"`** | `Download`, `Upload New Version`, `Zoom Out`, `Zoom In`, `Print`, Notifications — **no JS handlers** | `Client-Document.html`, `Client-UploadDocument.html`, `Client-Message.html` | **Static UI Only** |
| 13 | `Client-UploadDocument.html` | `frontend/client/` | Document upload interface with type/case selectors, notes, drag-and-drop zone, and simulated upload/error states | Client (Authenticated) | Sidebar (6 links + `Logout`), `Back to Documents` — **all `href="#"`** | `Choose File`, `Scan / Camera`, `Done`, `Remove`, `Try Again`, Notifications — **no `<form>`, no `<input type="file">`, no JS** | `Client-Document.html`, `Client-CaseDetails.html`, `ClientDashboard.html` | **Static UI Only** |
| 14 | `Client-Appointments.html` | `frontend/client/` | Upcoming & previous consultations list, expandable preparation instructions, and Request Consultation modal | Client (Authenticated) | Sidebar (6 links + `Logout` `href="#"`), `Message Office Regarding this Consultation` (`href="#"`), `Call Office` (`tel:+912025534100`), `Chamber Desk` (`href="#"`) | `Request Consultation` modal open/close/submit toast (working), `switchTab()` (`Previous` scrolls only), `toggleInstructions()` (working), `Add to Calendar`, `Reschedule`, `Cancel`, `Join Video Consultation`, `View Summary & Notes`, `View Summary` (no JS) | `ClientDashboard.html`, `Client-Message.html` | **Partial Interactive** (modal + toast + instructions drawer work; tab filter & action buttons incomplete) |
| 15 | `Client-Message.html` | `frontend/client/` | Client-to-advocate privileged message thread, PDF attachment card, message composer, and Matter Context sidebar | Client (Authenticated) | Sidebar (6 links + `Logout` `href="#"`), `Call Office` (`tel:+912025534100`), `Upload Document to Case Vault →` (`href="#"`), `Open Case Details & Vault` (`href="#"`), `Get Directions` (`href="#"`) | `Send Message` (`onsubmit="event.preventDefault()"` — no append/send), `Attach Document`, `Download` attachment — **no JS handlers** | `ClientDashboard.html`, `Client-CaseDetails.html`, `Client-UploadDocument.html`, `Client-Appointments.html` | **Static UI Only** |
| 16 | `Client-Payments.html` | `frontend/client/` | Outstanding invoice summary, completed payment record, mock Razorpay checkout (UPI/Card/Net Banking), payment history, and GST invoice preview | Client (Authenticated) | Sidebar (6 links + `Logout`) — **all `href="#"`** (note: no `Payments` item exists in sidebar!) | `Pay Now` (smooth scroll), `updatePaymentSelection()` (hides UPI block for non-UPI without showing Card/NetBanking inputs), `processMockPayment()` (spinner + `alert()`), `Print Receipt` (`window.print()`), `View Invoice`/`Download` (`alert()`), `Verify` & filter pills (no JS) | `ClientDashboard.html`, `Client-CaseDetails.html` | **Partial Interactive** (mock checkout & `alert()` demos; incomplete payment mode fields) |
| 17 | `AdvDashboard.html` | `frontend/advocate/` | Advocate command center with 4 KPI cards, "Needs Your Attention" list, Today's Appointments, Recent Activity timeline, and Quick Actions | Advocate (Authenticated) | 9-item Sidebar (`Dashboard`, `Inquiries`, `Clients`, `Cases`, `Documents`, `AI Assistant`, `Appointments`, `Payments`, `Reports`) + `Settings`, `Profile`, `Logout` — **all `href="#"`** | `Review` (2x), `View` (5x), Quick Actions (`New Inquiry`, `New Client`, `New Case`, `Upload Document`), Notifications, Mobile menu button — **no JS handlers** | `Adv-Clients.html`, `Adv-Cases.html`, `Adv-Appointments.html`, `Adv-AIFeatures.html` | **Static UI Only** |
| 18 | `Adv-Clients.html` | `frontend/advocate/` | Master-detail client directory & digital client folder (overview, cases, docs, appointment, payments, messages, private notes) + 3 modals | Advocate (Authenticated) | 5-item Sidebar (`Home`, `Clients`, `Cases`, `Appointments`, `AI Assistant`) + `Profile`, `Settings`, `Logout` (`href="#"`), `Message` (`#messages-section` anchor) | Working modals: `+ New Client` (with success state & chain to `+ New Case`), `+ New Case`, `Conflict Check` (`Check` reveals static result). Non-working: search, client card switching, `Open Case`, `Upload`, `Schedule Appointment`, `Record Payment`, `Send` message, `+ Add Note` | `AdvDashboard.html`, `Adv-Cases.html`, `Adv-Appointments.html` | **Partial Interactive** (3 modals toggle/submit statically; master-detail switching & inline actions static) |
| 19 | `Adv-Cases.html` | `frontend/advocate/` | Master-detail case workspace with case list, 6-stage stepper, Next Action callout, documents, payment summary, quick message, S.126 note, and New Case modal | Advocate (Authenticated) | 5-item Sidebar + `Profile`, `Settings`, `Logout` — **all `href="#"`** | Working: `+ New Case` modal open/close/submit-hide. Non-working: search, `Active`/`Completed` tabs, case card selection, `Update Status`, `Message Client`, `Upload`, `Review Document`, `Download All (.zip)`, `View`/`Review`, `Record Payment`, `Send Message`, `Edit Note` | `AdvDashboard.html`, `Adv-Clients.html`, `Adv-AIFeatures.html` | **Partial Interactive** (New Case modal toggles; workspace switching & actions static) |
| 20 | `Adv-Appointments.html` | `frontend/advocate/` | Advocate consultation schedule (`Today`, `Upcoming`, `Past`), focused Appointment Detail dossier, and New Appointment modal | Advocate (Authenticated) | 5-item Sidebar + `Profile`, `Settings` — **all `href="#"`** | Working: `+ New Appointment` modal open/close/`alert()`. Non-working: `Today`/`Upcoming`/`Past` tabs, card `View` buttons, `Confirm`, `Reschedule`, `Message Client`, `Cancel`, `Logout` | `AdvDashboard.html`, `Adv-Clients.html` | **Partial Interactive** (New Appointment modal works with `alert()`; tabs & dossier actions static) |
| 21 | `Adv-AIFeatures.html` | `frontend/advocate/` | 6-tool AI Assistant workspace (`Analyze Document`, `Generate Draft`, `Create Checklist`, `Summarize Case`, `Translate`, `Ask Legal Information`) + Recent AI Work | Advocate (Authenticated) | 5-item Sidebar + `Chamber Profile`, `Chamber Settings`, `Logout` — **all `href="#"`** | Working: `switchTab()` switches between all 6 AI panels. Non-working: all AI generation/analysis/save/download/copy/swap/translate/ask buttons & file dropzone; displays static demo outputs | `AdvDashboard.html`, `Adv-Cases.html` | **Partial Interactive** (tab switching works; all 6 AI workflows are static UI prototypes) |

---

## 2. Cross-Cutting Dependencies & Observations

- **Styling & Fonts:** All 21 files load Tailwind CSS via CDN (`https://cdn.tailwindcss.com` or `https://cdn.tailwindcss.com?plugins=forms,container-queries`) with inline `<script>` `tailwind.config` blocks and `<style>` tags. `frontend/assets/` (`css/`, `icons/`, `images/`, `js/`) is completely empty.
- **Icon Libraries:**
  - Google Material Symbols Outlined (used on all 6 public pages, `ClientLogin.html`, `Client-MyCases.html`, `Client-CaseDetails.html`, `Client-Appointments.html`, `Client-Message.html`, `Client-Payments.html`, `AdvDashboard.html`, `Adv-Cases.html`, `Adv-Appointments.html`). Note: 11 files include duplicate `<link>` tags for Material Symbols Outlined.
  - Phosphor Icons (`https://unpkg.com/@phosphor-icons/web`) used on `Client-Document.html`, `Client-DocumentPreview.html`, `Client-UploadDocument.html`.
  - Inline SVGs used on `ClientDashboard.html`, `Adv-Clients.html`, `Adv-AIFeatures.html`.
- **External Images:** All raster images (`Home.html` [3], `About.html` [3], `Resourses.html` [1 CSS background], `FAQ.html` [1], `ContactUs.html` [1 CSS background], `Client-Appointments.html` [1], `Client-Message.html` [1]) reference external `https://lh3.googleusercontent.com/aida-public/...` URLs. No local images exist in `frontend/assets/images/`.
- **AI Governance:** Every panel in `Adv-AIFeatures.html` displays explicit advocate-review disclaimers (e.g., *"AI output is for assistance only. Advocate review is required before relying on the result."* and *"AI DRAFT — REQUIRES ADVOCATE REVIEW"*).

---

## 3. Detailed Page-by-Page Audit

### 3.1 Public Website (`frontend/public/`)

#### 1. `frontend/public/Home.html`
- **Page Purpose & Intended User:** Public landing page for the chambers (`Adv. Sthirata Law Chambers` / `Adv. Ashutosh Vasantrao Minde`), presenting practice expertise, 4-step workflow, legal resources teaser, and a consultation form for unauthenticated visitors.
- **Header & Navigation Menu:**
  - Top Bar Council Rule 36 disclaimer banner.
  - Brand link (`Adv. Ashutosh Vasantrao Minde`, `href="#"`).
  - Desktop nav (`hidden md:flex`): `Home` (active), `About`, `Services`, `Resources`, `FAQ`, `Contact` — all `href="#"`.
  - Right controls: `chat` icon `<button>`, `language` (`EN`) `<button>`.
  - Mobile toggle: `menu` icon `<button class="md:hidden">` (no drawer exists).
- **Buttons & Clickable Elements (7 buttons, 25 `<a>` links):**
  - Hero buttons: `Request a consultation`, `View Case History` (no `onclick`).
  - Practice Expertise: `View All Services` (`href="#"`), 4x `LEARN MORE` (`href="#"`).
  - Legal Resources: 3x `Read Article` (`href="#"`).
  - Form submit button: `Schedule Appointment` (inside `<form>`, no handler).
  - Footer: 4 Quick Links (`Our Story`, `Practice Areas`, `Insights`, `Contact`), 4 Legal links (`Privacy Policy`, `Terms of Service`, `Disclaimer`, `Sitemap`), 2 circular icon links (`public`, `groups`) — all `href="#"`.
  - Fixed bottom-right WhatsApp FAB `<button>` (no handler).
- **Forms & Input Fields (1 `<form>`):**
  - No `action`, `method`, or `onsubmit`.
  - Inputs: `FULL NAME` (`type="text"`, placeholder `"John Doe"`), `CONTACT NO` (`type="tel"`, placeholder `"+91"`), `MATTER TYPE` (`<select>`: `Property Dispute`, `Documentation`, `Title Verification`, `Other Civil Matter`), `MESSAGE` (`<textarea>`, 4 rows). None have `name` attributes.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN (`forms,container-queries`), Google Fonts (`Source Serif 4`, `Source Sans 3`, duplicate `Material Symbols Outlined`), 1 CSS background image + 3 `<img>` tags (`lh3.googleusercontent.com`), inline JS adding/removing `.scale-98-active` on `mousedown`/`mouseup` (note: `.scale-98-active` CSS class is not even defined in `<style>`!).
- **Missing / Incomplete Functionality:** All 25 links are `href="#"`; no mobile menu drawer; consultation form submits nowhere (reloads page on submit); no link to Client or Advocate portal.

#### 2. `frontend/public/About.html`
- **Page Purpose & Intended User:** Chamber profile page detailing `Adv. Ashutosh Vasantrao Minde` (Enrolment `MAH/0000/2024`, LL.M University of Mumbai, 5+ Years PQE, Bombay High Court & District Courts, English/Marathi/Hindi), Chamber Philosophy, and Associate Advocates (`Adv. A. Kulkarni`, `Adv. S. Patil`) for prospective clients.
- **Header & Navigation Menu:** Brand `<div>` (not a link); `<nav class="hidden md:flex">` with 6 links (`Home`, `About` active, `Services`, `Resources`, `FAQ`, `Contact` — all `href="#"`); `chat` & `language` `<span>` icons; **no mobile menu toggle**.
- **Buttons & Clickable Elements (1 button, 9 `<a>` links):**
  - `Request a consultation` `<button>` (no handler; only button scale JS).
  - Footer links: `Privacy Policy`, `Terms of Service`, `Disclaimer` (`href="#"`).
- **Forms / Dropdowns / Tabs / Modals / Search:** None.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN (`forms,container-queries`), Google Fonts (`Source Sans 3`, `Source Serif 4`, duplicate `Material Symbols Outlined`), 3 portrait `<img>` tags (`lh3.googleusercontent.com`), inline button scale `mousedown`/`mouseup` script.
- **Missing / Incomplete Functionality:** All nav/footer links are `href="#"`; no mobile navigation; `Request a consultation` CTA and header icons are non-functional.

#### 3. `frontend/public/Services.html`
- **Page Purpose & Intended User:** Detailed Maharashtra property law services catalog (`Sale Deed`, `Gift Deed`, `Title Search`, `Mutation`, `Leave & License`, `Will Drafting`) with category filter pills and consultation CTA.
- **Header & Navigation Menu:** Brand `<div>`; 6 desktop nav links (`Services` active, all `href="#"`); `chat` & `language` `<span>` icons; no mobile menu toggle.
- **Buttons & Clickable Elements (11 buttons, 13 `<a>` links):**
  - 5 filter pill buttons: `All Services`, `Property Related`, `Documentation`, `Civil`, `Consultation`.
  - 6x `Request this service` buttons (one per service card — no handlers).
  - `Schedule a Consultation` `<a href="#">`.
  - Footer: `Home`, `About Chambers`, `Services`, `Privacy Policy`, `Terms of Service`, `Disclaimer` (all `href="#"`).
- **Forms / Dropdowns / Tabs / Modals / Search:** Filter pill tabs toggle active CSS classes via inline JS, but **do not filter the 6 service cards**.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN (`forms,container-queries`), Google Fonts (`Source Serif 4`, `Source Sans 3`, duplicate `Material Symbols Outlined`), inline JS for `.group` icon `FILL` hover and `.rounded-full` filter active state.
- **Missing / Incomplete Functionality:** Filter pills lack filtering logic; `Request this service` and `Schedule a Consultation` do not navigate or open a request form; all links are `href="#"`.

#### 4. `frontend/public/Resourses.html`
- **Page Purpose & Intended User:** Legal Knowledge Base with search bar, category filter pills, 5 article cards (1 featured + 4 small), and an embedded full sample article (*"Demystifying the Conveyance Deed Registration Process"*).
- **Header & Navigation Menu:** Brand `<div>` (`Adv. Ashutosh Vasantrao Minde`, though `<title>` and Featured Card author say `Adv. Ashutosh Vasantrao Bhide`); 6 desktop nav links (`Resources` active, all `href="#"`); `chat` & `language` `<span>` icons; no mobile toggle.
- **Buttons & Clickable Elements (5 buttons, 17 `<a>` links):**
  - 5 category pills: `All Resources`, `Property Registration`, `Stamp Duty`, `RERA Compliance`, `Documentation`.
  - Featured card & 4 small article cards (`cursor-pointer`, no click handlers).
  - `Request Consultation` `<a href="#">`.
  - Footer: `Case Studies`, `Legal Updates`, `Documentation Guide`, `Disclaimer`, `Privacy Policy`, `Contact`, `Terms of Service`, `Sitemap` (all `href="#"`).
- **Forms & Search:** 1 search `<input type="text" placeholder="Search articles...">` (no `<form>`, no JS filter).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN (`forms,container-queries`), Google Fonts, 1 CSS background image (`lh3.googleusercontent.com`), inline JS toggling active styles on `button.px-6`.
- **Missing / Incomplete Functionality:** Filename typo (`Resourses.html`); inconsistent advocate surname (`Bhide` vs `Minde`); article search, category filtering, and article-open actions are not implemented.

#### 5. `frontend/public/FAQ.html`
- **Page Purpose & Intended User:** Property law FAQ covering Stamp Duty, Registration, and General questions, plus a consultation callout banner.
- **Header & Navigation Menu:** Brand `<div>`; 6 desktop nav links (`FAQ` active, all `href="#"`); `chat` & `language` `<span>` icons; no mobile toggle.
- **Sidebar / In-Page Navigation:** Sticky `<aside>` with 3 category links: `Stamp Duty` (`#stamp-duty`), `Registration` (`#registration`), `General` (`#general`).
- **Buttons & Clickable Elements (5 buttons, 17 `<a>` links):**
  - 4 accordion header `<button onclick="toggleAccordion(this)">` elements (working expand/collapse).
  - 4x `Request a consultation` links inside accordion bodies (`href="#"`).
  - `Schedule Legal Audit` `<button>` (no handler).
  - Footer links: `Privacy Policy`, `Terms of Service`, `Disclaimer`, `Sitemap` (`href="#"`).
- **Forms & Search:** 1 search `<input type="text" placeholder="Search legal topics (e.g., 'Gift Deed', 'LBT', 'Stamp Duty')">` (no JS search logic).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN (`forms,container-queries`), Google Fonts, 1 `<img>` (`lh3.googleusercontent.com`), inline JS for `toggleAccordion()` and `scroll` spy on `aside nav a`.
- **Missing / Incomplete Functionality:** FAQ search input is static; `Schedule Legal Audit` and `Request a consultation` have no target; nav/footer links are `href="#"`.

#### 6. `frontend/public/ContactUs.html`
- **Page Purpose & Intended User:** Contact page with consultation inquiry form, immediate phone callout, contact details (phone, WhatsApp, email, Chakan office address), chamber hours, and office map card.
- **Header & Navigation Menu:** Brand `<a href="#">`; 6 desktop nav links (`Contact` active, all `href="#"`); `chat` & `language` `<button>` elements (no handlers); no mobile toggle.
- **Buttons & Clickable Elements (3 buttons, 16 `<a>` links):**
  - Form submit `<button>`: `Schedule Initial Review`.
  - `Call Chambers Now` `<a href="tel:+912212345678">` (mismatches displayed `+91 9096282875`).
  - `Connect on WhatsApp` `<a href="#">`.
  - `Get Directions` `<a href="https://maps.google.com" target="_blank">` (external link).
  - Footer: `Practice Areas`, `Case Studies`, `Resources`, `Privacy Policy`, `Terms of Service`, `Disclaimer` (`href="#"`).
- **Forms & Input Fields (1 `<form onsubmit="event.preventDefault()">`):**
  - `Full Name` (`type="text"`), `Phone Number` (`type="tel"`), `Email Address` (`type="email"`), `Purpose of Inquiry` (`<select>` with 5 options), `Detailed Message` (`<textarea>`). No `name` attributes or submission logic.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN (`forms,container-queries`), Google Fonts, 1 CSS map background image (`lh3.googleusercontent.com`), inline JS for label focus highlight and sticky nav shadow.
- **Missing / Incomplete Functionality:** Form submission does nothing (`event.preventDefault()` only); phone mismatch (`+912212345678` vs `+91 9096282875`); address mismatch (Chakan, Pune vs Nariman Point, Mumbai map).

---

### 3.2 Client Portal (`frontend/client/`)

#### 7. `frontend/client/ClientLogin.html`
- **Page Purpose & Intended User:** Minimal transactional login page for registered clients using mobile phone OTP.
- **Header & Navigation Menu:** Simplified header (no main nav): Brand `<span>` + `language` icon `<span>` (no handler).
- **Buttons & Clickable Elements (1 button, 4 `<a>` links):**
  - `Send OTP` (`type="submit"`).
  - `Support via WhatsApp` (`href="#"`), Footer (`Privacy Policy`, `Disclaimer`, `Terms of Service` — `href="#"`).
- **Forms & Input Fields (1 `<form onsubmit="event.preventDefault()">`):**
  - `phone` (`id="phone"`, `name="phone"`, `type="tel"`, `required`, stripped to 10 digits by inline JS).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN (`forms,container-queries`), Google Fonts, inline JS formatting phone digits and showing a 1.5s spinner followed by `alert("OTP sent successfully to the registered number.")`.
- **Missing / Incomplete Functionality:** No OTP entry field or verification step; no backend `/api/auth/login` call; no redirect to `ClientDashboard.html`.

#### 8. `frontend/client/ClientDashboard.html`
- **Page Purpose & Intended User:** Authenticated client home screen (`Rahul Patil`, `Client ID: P-204`) summarizing active cases (2), documents required (3), next appointment (`15 Sept`), pending payment (`₹5,000`), current matter `P-204` 5-step roadmap (`60% Complete`), action required docs, upcoming appointment, recent updates, and quick actions.
- **Header & Navigation Menu:** Top header with mobile `Toggle Menu` `<button onclick="toggleDrawer()">`, encrypted portal indicator, Notifications `<button>`, and `Rahul Patil` (`P-204`) avatar pill.
- **Sidebar Navigation:** Responsive off-canvas drawer (`#sidebar-drawer` + `#drawer-backdrop`) with `Home` (active), `My Cases` (badge `2`), `Documents`, `Appointments`, `Messages`, `Profile` (all `href="#"`), and `Logout` `<button>`. *(Missing `Payments` link.)*
- **Buttons & Clickable Elements (10 buttons, 6 `<a>` links):**
  - Sidebar close `<button>`, `Logout` `<button>`, mobile menu `<button>`, Notifications `<button>`.
  - Current Matter: `View Case` `<button>`.
  - Action Required: `Upload Documents` `<button>`.
  - Upcoming Appointment: `View Appointment` `<button>`.
  - Quick Actions: `Upload Document`, `View Case`, `Contact Office` `<button>`s.
- **Forms / Modals / Search:** None.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Lora`, `Plus Jakarta Sans`), inline SVG icons, inline JS `toggleDrawer()`.
- **Missing / Incomplete Functionality:** All 6 sidebar links and all dashboard action buttons have no target URLs or handlers; `Payments` is absent from sidebar.

#### 9. `frontend/client/Client-MyCases.html`
- **Page Purpose & Intended User:** Client case directory listing `P-204` (`Property Verification`), `P-205` (`Sale Deed`), and `P-206` (`Gift Deed`).
- **Header & Navigation Menu:** Mobile menu `<button>` (non-functional), `Chambers of Adv. Ashutosh Minde` indicator, Notifications `<button>`, `Rahul Patil` (`P-204`) avatar.
- **Sidebar Navigation:** Desktop-only (`hidden md:flex`) sidebar with `Home`, `My Cases` (active, badge `3`), `Documents`, `Appointments`, `Messages`, `Profile`, `Logout` — all `href="#"`.
- **Buttons & Clickable Elements (5 buttons, 11 `<a>` links):**
  - Filter tabs: `All (3)`, `Active (2)`, `Completed (1)` (no handlers).
  - 3x `View Case` `<a href="#">` links; `Need Help? Contact Office` `<a href="#">`.
- **Forms & Search:** Search `<input type="text" placeholder="Search by case ID or matter">` (no JS filter).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Plus Jakarta Sans`, `Source Serif 4`, `Material Symbols Outlined`). No inline `<script>`.
- **Missing / Incomplete Functionality:** Search and filter tabs do not work; mobile hamburger button has no drawer; all `View Case` and sidebar links are `href="#"`.

#### 10. `frontend/client/Client-CaseDetails.html`
- **Page Purpose & Intended User:** Detailed case view for `P-204` (`PROPERTY VERIFICATION`) featuring a 7-step progress timeline (`Step 5 of 7 Active`), pending upload list (`Index II`, `Previous Sale Deed`), Case Information summary, chronological chamber logs, and support callout.
- **Header & Navigation Menu:** Same as `Client-MyCases.html` (mobile menu button non-functional).
- **Sidebar Navigation:** Same 6-item + Logout desktop-only sidebar (`My Cases` active, badge `3`, all `href="#"`).
- **Buttons & Clickable Elements (4 buttons, 8 `<a>` links):**
  - `Back to My Cases` (`href="#"`).
  - `Upload Documents` `<button>`, `Message Office` `<button>` (no handlers).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Plus Jakarta Sans`, `Source Serif 4`, `Material Symbols Outlined`). No inline `<script>`.
- **Missing / Incomplete Functionality:** Hardcoded to `P-204`; action buttons and links have no navigation; mobile menu button has no drawer.

#### 11. `frontend/client/Client-Document.html`
- **Page Purpose & Intended User:** Categorized client document vault (`Property Documents` [4 items badge, 6 cards shown], `Identity Documents` [2 items], `Legal Documents & Drafts` [2 items]) with Action Required banner for missing `Index II`.
- **Header & Navigation Menu:** Fixed header (`pl-64` container), Notifications `<button>`, `Rahul Patil` (`P-204`) avatar; **no mobile menu button**.
- **Sidebar Navigation:** Fixed `w-64` sidebar (`Documents` active, `My Cases` badge `3`, all `href="#"`).
- **Buttons & Clickable Elements (13 buttons, 8 `<a>` links):**
  - `Upload Document` `<a href="#">`, `Upload Index II` `<button>`.
  - Document cards: 5x `View` buttons, `Upload` (Index II), `Details` & `Replace` (Previous Sale Deed), `View Draft` (Draft Agreement to Sale), `Upload if needed` (Special Power of Attorney) — all without handlers.
- **Dropdowns:** Case switcher `<select>` (`P-204`, `P-205`, `P-206`) with no `onchange` handler.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Phosphor Icons CDN (`@phosphor-icons/web`), Google Fonts (`Cinzel`, `Plus Jakarta Sans`, `Source Serif 4`). No inline `<script>`.
- **Missing / Incomplete Functionality:** Case switcher, document preview links, and upload triggers have no handlers; fixed sidebar breaks mobile layout; badge says `4 items` under Property Documents while 6 cards are rendered.

#### 12. `frontend/client/Client-DocumentPreview.html`
- **Page Purpose & Intended User:** Document preview & audit metadata view showing a simulated `DEED OF ABSOLUTE SALE` (`Sale_Deed_Registered_Baner_2018.pdf`), Document Information card, Advocate Office Note, and Document Status Guide.
- **Header & Navigation Menu:** Fixed `pl-64` layout, Notifications `<button>`, `Rahul Patil` avatar; no mobile toggle.
- **Sidebar Navigation:** Same fixed `w-64` sidebar (`Documents` active, all `href="#"`).
- **Buttons & Clickable Elements (6 buttons, 9 `<a>` links):**
  - `Back to Documents` (`href="#"`), `Need clarification? Message Office` (`href="#"`).
  - `Download`, `Upload New Version`, `Zoom Out`, `Zoom In`, `Print` `<button>`s (no JS handlers).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Phosphor Icons CDN, Google Fonts. No inline `<script>`.
- **Missing / Incomplete Functionality:** Viewer is static HTML, not dynamic PDF/image rendering; zoom, print, download, and upload new version controls do nothing; no mobile responsiveness.

#### 13. `frontend/client/Client-UploadDocument.html`
- **Page Purpose & Intended User:** Document upload workflow allowing clients to select Document Type, Related Case, optional notes, and upload a file.
- **Header & Navigation Menu:** Fixed `pl-64` layout, Notifications `<button>`, `Rahul Patil` avatar; no mobile toggle.
- **Sidebar Navigation:** Same fixed `w-64` sidebar (`Documents` active, all `href="#"`).
- **Buttons & Clickable Elements (6 buttons, 8 `<a>` links):**
  - `Back to Documents` (`href="#"`).
  - `Choose File`, `Scan / Camera` (`md:hidden`), `Done`, `Remove` (`×`), `Try Again` (all lack JS handlers).
- **Form Fields (No `<form>` tag!):**
  - `Document Type` `<select>` (9 options, `index2` selected).
  - `Related Case` `<select>` (`P-204`, `P-205`, `P-206`).
  - `Optional Description / Notes for Advocate` `<textarea>`.
  - Drag-and-drop area `<div>` (**no `<input type="file">`**).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Phosphor Icons CDN, Google Fonts. No inline `<script>`.
- **Missing / Incomplete Functionality:** Missing `<form>` and `<input type="file">`; static "Upload Complete" and "Upload Error" boxes are both displayed simultaneously; no upload API integration or mobile drawer.

#### 14. `frontend/client/Client-Appointments.html`
- **Page Purpose & Intended User:** Client appointments hub showing `Upcoming` (2 consultations: offline chamber hearing + virtual session) and `Previous` (2 completed consultations) plus a `Request Consultation` modal.
- **Header & Navigation Menu:** Fixed `pl-[260px]` layout, `Chambers of Adv. Ashutosh Minde`, Notifications icon `<div>`, `Rahul Patil` (`P-204`). **Missing `<title>` tag.**
- **Sidebar Navigation:** Fixed `w-[260px]` sidebar (`Appointments` active, `My Cases` badge `3`, all `href="#"`).
- **Buttons & Clickable Elements (14 buttons, 10 `<a>` links):**
  - `Request Consultation` (`#requestBtn` -> opens `#bookingModal`).
  - Tabs: `Upcoming (2)`, `Previous (2)` (`switchTab()`).
  - Card actions: `View Preparation & Notes` (`toggleInstructions()` — working), `Add to Calendar`, `Reschedule`, `Cancel`, `Join Video Consultation`, `Options`, `View Summary & Notes`, `View Summary` (all non-functional).
  - Links: `Message Office Regarding this Consultation` (`href="#"`), `Call Office` (`tel:+912025534100`), `Chamber Desk` (`href="#"`).
- **Modals & Forms (`#bookingModal`):**
  - `<form onsubmit="handleRequestSubmit(event)">` with Associated Matter (static `Case P-204` div), `Consultation Type` `<select>`, `Preferred Time Window` `<select>`, `Purpose / Key Queries` `<textarea>`, `Dismiss` & `Confirm Request` buttons -> closes modal and shows `#toastNotification`.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Source Sans 3`, `Source Serif 4`, duplicate `Material Symbols Outlined`), 1 advocate `<img>` (`lh3.googleusercontent.com`), inline JS (`toggleInstructions`, `switchTab`, modal + toast).
- **Missing / Incomplete Functionality:** `switchTab('previous')` only scrolls without filtering; calendar/reschedule/cancel/join/summary buttons do nothing; missing `<title>`; fixed sidebar breaks mobile view.

#### 15. `frontend/client/Client-Message.html`
- **Page Purpose & Intended User:** Privileged client-advocate messaging interface for `Case P-204`, with priority phone banner, message history, PDF attachment card, composer form, and right-hand `Matter Context` / `Chamber Protocol` / `Chambers Heritage` cards.
- **Header & Navigation Menu:** Fixed `pl-[260px]` layout; **missing `<title>` tag**.
- **Sidebar Navigation:** Fixed `w-[260px]` sidebar (`Messages` active, all `href="#"`).
- **Buttons & Clickable Elements (3 buttons, 11 `<a>` links):**
  - `Call Office (+91 20 2553 4100)` (`tel:+912025534100`).
  - `Upload Document to Case Vault →` (`href="#"`), `Open Case Details & Vault` (`href="#"`), `Get Directions` (`href="#"`).
  - Attachment `Download` `<button>`, composer `Attach Document` `<button>`, `Send Message` `<button type="submit">` (no JS handlers).
- **Forms & Inputs (1 `<form id="messageForm" onsubmit="event.preventDefault()">`):**
  - `#messageInput` `<textarea>` ("Press Ctrl+Enter to send" hint, but no `keydown` or `submit` handler).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (duplicate `Material Symbols Outlined`), 1 chamber `<img>` (`lh3.googleusercontent.com`). No custom JS beyond `onsubmit="event.preventDefault()"`.
- **Missing / Incomplete Functionality:** Sending messages, attaching files, Ctrl+Enter shortcut, and downloading attachments do not work; missing `<title>`; no mobile drawer.

#### 16. `frontend/client/Client-Payments.html`
- **Page Purpose & Intended User:** Client billing & checkout page showing `INV-1032` (`₹5,000` due), recent payment card (`TXN-204589`), mock Razorpay checkout (UPI / Card / Net Banking), payment history (`INV-1024`, `INV-1018`), and GST Invoice Preview (`INV-1024`).
- **Header & Navigation Menu:** Fixed `pl-[260px]` layout; **missing `<title>` tag**.
- **Sidebar Navigation:** Fixed `w-[260px]` sidebar (`Home`, `My Cases`, `Documents`, `Appointments`, `Messages`, `Profile`, `Logout` — all `href="#"`). **None is marked active, and `Payments` is missing from the sidebar.**
- **Buttons & Clickable Elements (13 buttons, 7 `<a>` links):**
  - `Pay Now` (smooth-scrolls to `#checkout-card`).
  - `View Invoice`, `Download Receipt (PDF)`, `Invoice` (2x), `Receipt` (2x), `Download Tax Invoice` (all call `alert(...)`).
  - `Print Receipt` (calls `window.print()`).
  - Filter pills `All Records`, `FY 2026-27` (no JS); UPI `Verify` button (no JS); `Pay Securely ₹5,000` (`processMockPayment()` -> spinner + `alert()`).
- **Forms & Inputs (No `<form>` tag):**
  - 3 radio inputs (`name="payment-mode"`: `upi`, `card`, `netbanking`) calling `updatePaymentSelection(this)`.
  - 1 UPI VPA `<input type="text" placeholder="rahulpatil@okaxis">`.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (duplicate `Material Symbols Outlined`), inline JS (`updatePaymentSelection`, `processMockPayment`).
- **Missing / Incomplete Functionality:** Selecting Card or Net Banking hides UPI input without rendering Card/Net Banking fields; no real payment gateway; filter pills & UPI verify are non-functional; missing `<title>`; orphaned from sidebar; no mobile toggle.

---

### 3.3 Advocate Portal (`frontend/advocate/`)

#### 17. `frontend/advocate/AdvDashboard.html`
- **Page Purpose & Intended User:** Primary advocate command center (`Adv. Ashutosh Minde`) displaying 4 KPI cards (`Today's Appointments`: 5, `New Inquiries`: 8, `Documents to Review`: 14, `AI Reviews`: 3), `Needs Your Attention` (4 items), `Today's Appointments` (3 items), `Recent Activity` (4 timeline items), and `Quick Actions` (4 shortcuts).
- **Header & Navigation Menu:** Sticky header with mobile `menu` `<button>` (no drawer/JS), `LawConnect | Chambers of Adv. Ashutosh Vasantrao Minde`, `AI Review 3` badge, Notifications `<button>`, `Adv. Ashutosh Minde` avatar pill.
- **Sidebar Navigation (9 Primary Items + 3 Bottom Items — Desktop `hidden md:flex`):**
  - Primary: `Dashboard` (active), `Inquiries` (`8`), `Clients`, `Cases` (`24 active`), `Documents` (`14`), `AI Assistant` (`3 reviews`), `Appointments` (`5 today`), `Payments`, `Reports`.
  - Bottom: `Settings`, `Profile`, `Logout`. All 12 links use `href="#"`.
- **Buttons & Clickable Elements (13 buttons, 12 `<a>` links):**
  - `Needs Your Attention`: `Review` (Document Review), `Review` (AI Draft Review), `View` (Missing Documents), `View` (New Inquiry).
  - `Today's Appointments`: 3x `View` buttons.
  - `Quick Actions`: `New Inquiry`, `New Client`, `New Case`, `Upload Document`.
  - Mobile menu `<button>`, Notifications `<button>`. None have handlers.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Cinzel`, `Plus Jakarta Sans`, `Source Serif 4`, `Material Symbols Outlined`). No custom `<script>`.
- **Missing / Incomplete Functionality:** All 12 sidebar links and all 13 buttons are non-functional; 6 sidebar items (`Inquiries`, `Documents`, `Payments`, `Reports`, `Settings`, `Profile`) have no corresponding pages in `frontend/advocate/`; mobile menu button has no drawer.

#### 18. `frontend/advocate/Adv-Clients.html`
- **Page Purpose & Intended User:** Master-detail client directory (3 visible clients: `Rahul Patil` `CL-1024`, `Amit Shah` `CL-1025`, `Sneha Kulkarni` `CL-1026`) and Digital Client Folder workspace for the selected client, plus modals for onboarding clients, creating cases, and running conflict checks.
- **Header & Navigation Menu:** Sticky header (`Advocate Portal / Client Directory & Digital Folders`), Notifications `<button>`, `Adv. Ashutosh Minde` avatar.
- **Sidebar Navigation (5 Primary Items + 3 Bottom Items):**
  - `Home`, `Clients` (active, badge `18`), `Cases`, `Appointments`, `AI Assistant`, `Profile`, `Settings`, `Logout` — all `href="#"`.
- **Buttons, Links & Modals (29 buttons, 10 `<a>` links, 3 modals):**
  - Top bar: `Search clients...` input (pre-filled `"Rahul Patil"`, no JS), `+ New Client` (`#new-client-modal`).
  - Client roster: `Open Folder` / 2x `Open` buttons (no JS), `Load 15 archived clients` (`href="#"`).
  - Client Dossier actions: `+ New Case` (`#new-case-modal`), `Message` (`href="#messages-section"` anchor), `Conflict Check` (`#conflict-check-modal`), 2x `Open Case`, `View All`, `Upload`, 3x `View`, `Review`, `Schedule Appointment`, `View Appointment`, `Record Payment`, `Send` message, `+ Add Note` — only the 3 modal triggers and `#messages-section` anchor work.
  - `#new-client-modal`: `<form>` with Full Name, Mobile Number, Email, Address/Jurisdiction, Preferred Language radios (`Marathi`, `English`, `Hindi`), `Create Client` -> swaps to `#new-client-success` (`Client ID: CL-1027`) with `Create Case` and `Done` buttons.
  - `#conflict-check-modal`: Party Name, Opposing Party, Property Owner inputs + `Check` button -> reveals static `#conflict-result` ("No potential conflict found.").
  - `#new-case-modal`: Matter/Case Title, Service Type `<select>`, Property Location, Initial Next Step, `Create Case Folder` button (hides modal).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Plus Jakarta Sans`, `Source Serif 4`), inline SVG icons. No external JS; all interactivity via inline `onclick`/`onsubmit`.
- **Missing / Incomplete Functionality:** Client search and roster switching do not work; dossier action buttons (cases, docs, appointments, payments, chat, notes) are static; modals do not persist or append records.

#### 19. `frontend/advocate/Adv-Cases.html`
- **Page Purpose & Intended User:** Master-detail legal case workspace showing active/completed case cards (`P-204`, `D-118`, `G-041`, `PD-087`) and detailed case workspace for `P-204` (6-stage stepper, Next Action Required, 4-tile metadata, 4 attached documents, Payment Summary, Client Quick Message Box, Section 126 Privileged Chambers Note) + Create New Case modal.
- **Header & Navigation Menu:** Fixed `pl-72` layout (`LawConnect | Chambers of Adv. Ashutosh Vasantrao Minde • Advocate Portal`); **missing `<title>` tag**.
- **Sidebar Navigation (5 Primary Items + 3 Bottom Items):** Fixed `w-72` sidebar (`Home`, `Clients`, `Cases` active, `Appointments`, `AI Assistant`, `Profile`, `Settings`, `Logout` — all `href="#"`).
- **Buttons, Links & Modals (25 buttons, 8 `<a>` links, 1 modal):**
  - `New Case` -> opens `#new-case-modal` (`<form>` with Auto-generated ID `Matter ID: P-205`, Client `<select>`, Case Name, Service Type `<select>` [12 options], Location, Brief Scope `<textarea>`, `Cancel`, `Create Case Folder`).
  - Search `<input>`, `Active (14)` / `Completed (32)` tabs, 3x `Open Case` buttons, toolbar (`Update Status`, `Message Client`, `Upload`, `More Options`), `Review Document`, `Download All (.zip)`, `Upload`, 3x `View`, `Review`, `Record Payment`, `Download Ledger`, `Send Message`, `Edit Note` — all lack JS handlers.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Source Sans 3`, `Source Serif 4`, duplicate `Material Symbols Outlined`). No mobile toggle.
- **Missing / Incomplete Functionality:** Missing `<title>`; fixed `w-72` sidebar breaks mobile view; search, filter tabs, case selection, and all workspace actions are static.

#### 20. `frontend/advocate/Adv-Appointments.html`
- **Page Purpose & Intended User:** Advocate consultation schedule (`Today` [3], `Upcoming` [2], `Past` [24]) with sticky Appointment Detail card (`Rahul Patil`, `12 September 2026`, `10:30 AM`) and Schedule New Appointment modal.
- **Header & Navigation Menu:** Sticky header (`Chambers Docket / Appointments`), Notifications `<button>`, `Adv. Ashutosh Minde` avatar.
- **Sidebar Navigation (5 Primary Items + 3 Bottom Items):** `Home`, `Clients`, `Cases`, `Appointments` (active), `AI Assistant`, `Profile`, `Settings` (`href="#"`), `Logout` (`<button>`).
- **Buttons, Links & Modals (16 buttons, 7 `<a>` links, 1 modal):**
  - `+ New Appointment` -> opens `#new-appointment-modal` (`<form>` with Client `<select>`, Date, Time, Purpose/Matter, Consultation Type radios, Notes `<textarea>`, `Cancel`, `Schedule Appointment` -> hides modal + `alert('Appointment scheduled successfully.')`).
  - Tabs: `Today (3)`, `Upcoming (2)`, `Past (24)` (no JS).
  - Cards: `Viewing`, 2x `View` (no JS).
  - Detail panel: `Confirm`, `Reschedule`, `Message Client`, `Cancel` (no JS).
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Cinzel`, `Plus Jakarta Sans`, typo `Source+Serif_4`, `Material Symbols Outlined`).
- **Missing / Incomplete Functionality:** Tab switching, appointment selection, and dossier action buttons do nothing; font URL typo (`Source+Serif_4`); fixed sidebar has no mobile collapse.

#### 21. `frontend/advocate/Adv-AIFeatures.html`
- **Page Purpose & Intended User:** Advocate-only AI Assistant workspace providing 6 specialized legal productivity tools (`Analyze Document`, `Generate Draft`, `Create Checklist`, `Summarize Case`, `Translate`, `Ask Legal Information`) and a `Recent AI Work` repository, with explicit advocate-review safeguards.
- **Header & Navigation Menu:** Fixed `h-16` header (`Chambers Docket / AI Assistant`, `Advocate Review Mandatory` status pill, Notifications `<button>`, `Adv. Ashutosh Minde` avatar).
- **Sidebar Navigation (5 Primary Items + 3 Bottom Items):** `Home`, `Clients` (`18`), `Cases` (`24`), `Appointments` (`3 today`), `AI Assistant` (active), `Chamber Profile`, `Chamber Settings`, `Logout` — all `href="#"`.
- **Tabs & Panels (6 Tool Cards + 6 Panels, 40 buttons, 8 `<a>` links):**
  - `switchTab(toolId)` (working) switches `.tool-tab.active` and `.tool-panel.active`:
    1. **Analyze Document (`#panel-analyze`):** Dropzone, `Select from Case Files`, `Re-Analyze Document`, extracted facts grid (`7/12 Extract`), yellow `Review Flags` (`Page 7 may be missing`, `Signature not detected`, `One field may require verification`), mandatory disclaimer, `Save to Case`, `Analyze Another`, `Back to Assistant`.
    2. **Generate Draft (`#panel-draft`):** Document Type `<select>` (9 types), Client & Matter `<select>`, Important Details `<textarea>`, Special Instructions `<input>`, `Generate Draft`, preview banner (`AI DRAFT — REQUIRES ADVOCATE REVIEW`), sample `DEED OF ABSOLUTE SALE`, `Edit Draft`, `Regenerate`, `Download (.docx)`, `Save to Case`.
    3. **Create Checklist (`#panel-checklist`):** Matter Type `<select>` (10 types), `Create Checklist`, `+ Add Item`, 5 checklist rows with `Edit`/`Remove`, `Save Checklist`, `Attach to Case`.
    4. **Summarize Case (`#panel-summary`):** Active Legal Matter `<select>`, `Summarize`, concise brief (`P-204`), Documents Received, Missing/Pending, Important Information, Next Action (`Take Action`), `Save to Case Docket`.
    5. **Translate (`#panel-translate`):** `Marathi (मराठी)` ↔ `English` swap button, `Clear`, Marathi legal `<textarea>`, `Translate`, English output card, `Copy`, mandatory notice (`"AI-generated translation — review before official use."`).
    6. **Ask Legal Information (`#panel-ask`):** Sample statutory Q&A thread (MLRC 1966 & Registration Act 1908), `Copy Response`, question `<input>`, `Ask AI` button.
  - Bottom `Recent AI Work`: 4 static cards (`Document Analysis`, `Draft Generated`, `Checklist Created`, `Translation`) with no click handlers.
- **CSS / JS / Images / External Dependencies:** Tailwind CDN, Google Fonts (`Cinzel`, `Plus Jakarta Sans`, `Source Serif 4`), inline SVG icons, inline JS `switchTab(toolId)`.
- **Missing / Incomplete Functionality:** All AI action buttons, file upload/dropzone, editable draft/checklist states, copy/download actions, and `Recent AI Work` cards are static UI without JS or backend AI/RAG API wiring; OCR for scanned documents does not yet have a dedicated UI option or status indicator; fixed `w-64` + `overflow-hidden` layout is not mobile-collapsible.
