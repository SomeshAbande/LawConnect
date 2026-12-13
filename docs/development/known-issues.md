# LawConnect – Known Issues & Frontend Audit Findings

This document records every broken link, missing feature, UI inconsistency, and technical gap identified during the audit of the 21 existing HTML files in `frontend/`. No files were modified during this audit.

---

## 1. Critical Navigation & Routing Issues

1. **All Internal Links Are Non-Functional (`href="#"`)**
   - Every single cross-page navigation link across all 21 HTML files (`frontend/public/`, `frontend/client/`, `frontend/advocate/`) points to `href="#"` instead of actual page files or Flask routes.
   - Only a few intra-page anchor links (`#stamp-duty`, `#registration`, `#general` in `FAQ.html`; `#messages-section` in `Adv-Clients.html`), `tel:` links (`ContactUs.html`, `Client-Appointments.html`, `Client-Message.html`), and `https://maps.google.com` (`ContactUs.html`) resolve to real targets.

2. **Public Website Has No Entry Point to Portals**
   - None of the 6 public pages (`Home.html`, `About.html`, `Services.html`, `Resourses.html`, `FAQ.html`, `ContactUs.html`) contain a link or button to `ClientLogin.html` or an Advocate Login page.

3. **Client Sidebar Missing `Payments` Navigation Link**
   - `frontend/client/Client-Payments.html` exists as a full page, but **none** of the 9 authenticated client portal sidebars include a `Payments` link.
   - As a result, `Client-Payments.html` is unreachable from the sidebar, and no sidebar item is marked active when viewing `Client-Payments.html`.

4. **Sidebars Reference Pages That Do Not Exist**
   - **Client Portal:** All 9 authenticated client pages include a `Profile` sidebar link, but no client profile HTML page exists.
   - **Advocate Portal (`AdvDashboard.html`):** Sidebar includes `Inquiries`, `Documents`, `Payments`, `Reports`, `Settings`, and `Profile`, none of which have corresponding HTML files in `frontend/advocate/`.
   - **Advocate Portal (`Adv-Clients.html`, `Adv-Cases.html`, `Adv-Appointments.html`, `Adv-AIFeatures.html`):** Sidebars include `Profile`/`Chamber Profile` and `Settings`/`Chamber Settings`, which do not exist.
   - **Public Website:** Footer links reference `Privacy Policy`, `Terms of Service`, `Disclaimer`, `Sitemap`, and `Case Studies`, which do not exist.

5. **No Advocate Login Page**
   - `frontend/client/ClientLogin.html` exists for clients, but there is no `AdvocateLogin.html` (or unified portal login) for advocates.

6. **Advocate Dashboard Count & Sidebar Divergence**
   - The audit expected two advocate dashboard HTML files for comparison, but **only one** exists in the workspace: `frontend/advocate/AdvDashboard.html`.
   - Furthermore, `AdvDashboard.html` uses a **9-item primary sidebar** (`Dashboard`, `Inquiries`, `Clients`, `Cases`, `Documents`, `AI Assistant`, `Appointments`, `Payments`, `Reports`), whereas `Adv-Clients.html`, `Adv-Cases.html`, `Adv-Appointments.html`, and `Adv-AIFeatures.html` use a **5-item primary sidebar** (`Home`, `Clients`, `Cases`, `Appointments`, `AI Assistant`).

---

## 2. Missing & Incomplete Functionality (By Section)

### 2.1 Public Website (`frontend/public/`)

- **`Home.html`:**
  - Header `chat` button, `EN` language toggle button, and mobile menu toggle button (`md:hidden`) have no click handlers or drawers.
  - Hero buttons (`Request a consultation`, `View Case History`) have no `onclick` or `href`.
  - Contact form (`<form>`) has no `action`, `method`, submit handler, or `name` attributes on inputs (`FULL NAME`, `CONTACT NO`, `MATTER TYPE`, `MESSAGE`).
  - Floating WhatsApp FAB button has no link or click handler.
- **`About.html`:**
  - Header `chat` and `language` icons are `<span>` tags with `cursor-pointer` and no handlers.
  - No mobile navigation menu or toggle button (`<nav class="hidden md:flex ...">`).
  - `Request a consultation` button has no handler.
- **`Services.html`:**
  - Service category filter pills (`All Services`, `Property Related`, `Documentation`, `Civil`, `Consultation`) only toggle button CSS classes in JS; they **do not filter** the 6 service cards (cards lack category `data-*` attributes).
  - All 6 `Request this service` buttons have no click handlers.
  - Header `chat`/`language` icons have no handlers; no mobile navigation menu.
- **`Resourses.html`:**
  - **Filename typo:** File is named `Resourses.html` instead of `Resources.html`.
  - Search bar (`Search articles...`) has no JavaScript filtering.
  - Category filter pills only toggle active button styles (`px-6` selector); they do not filter the article cards.
  - Featured card and 4 article cards have `cursor-pointer` but no click action or detail view.
  - Header `chat`/`language` icons have no handlers; no mobile navigation menu.
- **`FAQ.html`:**
  - Search input (`Search legal topics...`) has no JavaScript filtering for FAQ accordion items.
  - Header `chat`/`language` icons have no handlers; no mobile navigation menu.
  - `Schedule Legal Audit` button has no handler.
  - Sidebar scroll-spy works (`window.scroll`), but `Request a consultation` links inside accordions are `href="#"`.
- **`ContactUs.html`:**
  - Contact form has `onsubmit="event.preventDefault()"` with **no validation, feedback toast, or submission logic**, and inputs lack `name` attributes.
  - Header `chat` and `language` buttons have no handlers; no mobile navigation menu.
  - `Connect on WhatsApp` link is `href="#"`.

### 2.2 Client Portal (`frontend/client/`)

- **`ClientLogin.html`:**
  - Submitting phone number shows a spinner and `alert("OTP sent successfully to the registered number.")`, but there is **no OTP input field, verification step, resend timer, or redirect** to `ClientDashboard.html`.
  - Header `language` icon and `Support via WhatsApp` (`href="#"`) are non-functional.
- **`ClientDashboard.html`:**
  - Sidebar mobile drawer (`toggleDrawer()`) works, but all sidebar nav links (`Home`, `My Cases`, `Documents`, `Appointments`, `Messages`, `Profile`) are `href="#"` and `Logout` button has no handler.
  - Notification bell, `View Case` (2x), `Upload Documents`, `View Appointment`, `Upload Document`, and `Contact Office` buttons have no handlers.
- **`Client-MyCases.html`:**
  - Search input (`Search by case ID or matter`) and filter tabs (`All (3)`, `Active (2)`, `Completed (1)`) have no JavaScript filtering.
  - Mobile hamburger `<button>` exists in DOM, but there is **no off-canvas drawer and no JS toggle**.
  - Notification bell and all 3 `View Case` links (`href="#"`) are non-functional.
- **`Client-CaseDetails.html`:**
  - Hardcoded to Case `P-204`; does not accept a query/route parameter.
  - Mobile hamburger `<button>` has no drawer or JS toggle.
  - `Upload Documents` and `Message Office` buttons have no handlers; `Back to My Cases` is `href="#"`.
- **`Client-Document.html`:**
  - Case switcher `<select>` (`P-204`, `P-205`, `P-206`) has no `onchange` handler to switch displayed documents.
  - All card action buttons (`View`, `Upload`, `Details`, `Replace`, `View Draft`, `Upload if needed`, `Upload Index II`) and `Upload Document` link (`href="#"`) have no handlers.
  - Fixed `w-64` sidebar + `pl-64` layout has **no mobile menu toggle**, causing layout overflow/clipping on mobile screens.
- **`Client-DocumentPreview.html`:**
  - Document viewer is hardcoded static HTML (`Sale_Deed_Registered_Baner_2018.pdf`), not a real PDF/image renderer.
  - Toolbar controls (`Zoom Out`, `Zoom In`, `Print`) and header buttons (`Download`, `Upload New Version`) have no JS handlers.
  - Fixed sidebar layout has no mobile menu toggle.
- **`Client-UploadDocument.html`:**
  - Contains **no `<form>` element and no `<input type="file">`** — file selection and drag-and-drop do not work.
  - `Choose File`, `Scan / Camera`, `Done`, `Remove` (`×`), and `Try Again` buttons have no JS handlers.
  - Both simulated status boxes ("Upload Complete" and "Unable to upload the document") are rendered simultaneously on initial load.
  - Fixed sidebar layout has no mobile menu toggle.
- **`Client-Appointments.html`:**
  - `switchTab('previous')` only scrolls to `#previousSection` and does not hide `#upcomingSection`; clicking `Upcoming` only scrolls to top.
  - `Add to Calendar`, `Reschedule`, `Cancel`, `Join Video Consultation`, `Options`, `View Summary & Notes`, and `View Summary` buttons have no handlers.
  - Fixed `w-[260px]` sidebar + `pl-[260px]` has no mobile drawer/toggle.
  - Missing `<title>` tag in `<head>`.
- **`Client-Message.html`:**
  - `#messageForm` has `onsubmit="event.preventDefault()"` with no JS logic to append/send messages, no `Ctrl+Enter` handler, and no file input for `Attach Document`.
  - Attachment `Download` button has no handler; `Upload Document to Case Vault →`, `Open Case Details & Vault`, and `Get Directions` are `href="#"`.
  - Fixed `w-[260px]` sidebar + `pl-[260px]` has no mobile drawer/toggle.
  - Missing `<title>` tag in `<head>`.
- **`Client-Payments.html`:**
  - Selecting `Credit / Debit Card` or `Net Banking` hides `#upi-input-block` but **does not reveal Card or Net Banking input fields**.
  - UPI `Verify` button and `All Records` / `FY 2026-27` filter buttons have no JS handlers.
  - `View Invoice`, `Download Receipt (PDF)`, `Invoice`, `Receipt`, `Download Tax Invoice`, and `Pay Securely ₹5,000` use `alert()` placeholders.
  - Fixed `w-[260px]` sidebar + `pl-[260px]` has no mobile drawer/toggle.
  - Missing `<title>` tag in `<head>`.

### 2.3 Advocate Portal (`frontend/advocate/`)

- **`AdvDashboard.html`:**
  - Mobile menu button (`md:hidden`) has no drawer or JS toggle.
  - Notification bell, all 4 `Needs Your Attention` buttons (`Review`, `Review`, `View`, `View`), all 3 `Today's Appointments` `View` buttons, and all 4 `Quick Actions` buttons (`New Inquiry`, `New Client`, `New Case`, `Upload Document`) have no handlers.
- **`Adv-Clients.html`:**
  - Search input (`Search clients...`, pre-filled with `"Rahul Patil"`) has no JS filter.
  - Clicking client cards (`Rahul Patil`, `Amit Shah`, `Sneha Kulkarni`) or `Open` / `Open Folder` buttons does not update the right-hand client dossier panel.
  - Action buttons inside dossier (`Open Case`, `View All`, `Upload`, `View`, `Review`, `Schedule Appointment`, `View Appointment`, `Record Payment`, `Send` message, `+ Add Note`) have no handlers.
  - `#new-client-modal` form transitions to `#new-client-success` on submit, but does not actually add the client to the roster or reset form state on reopen.
  - `#new-case-modal` submit button simply hides the modal without saving or validating.
  - `#conflict-check-modal` `Check` button always reveals the static `"No potential conflict found."` box regardless of inputs.
- **`Adv-Cases.html`:**
  - Search input and `Active (14)` / `Completed (32)` tabs have no JS handlers.
  - Clicking case cards (`P-204`, `D-118`, `G-041`, `PD-087`) or `Open Case` does not switch the right-hand workspace.
  - Toolbar & detail buttons (`Update Status`, `Message Client`, `Upload`, `More Options`, `Review Document`, `Download All (.zip)`, `View`, `Review`, `Record Payment`, `Download Ledger`, `Send Message`, `Edit Note`) have no handlers.
  - `#new-case-modal` form closes on submit without creating a case.
  - Fixed `w-72` sidebar + `pl-72` has no mobile menu toggle.
  - Missing `<title>` tag in `<head>`.
- **`Adv-Appointments.html`:**
  - `Today (3)` / `Upcoming (2)` / `Past (24)` tabs and card `Viewing` / `View` buttons have no JS handlers.
  - Detail panel action buttons (`Confirm`, `Reschedule`, `Message Client`, `Cancel`) have no handlers.
  - `#new-appointment-modal` submits with `alert('Appointment scheduled successfully.')` without adding to the list.
  - Fixed `w-64` sidebar without mobile collapse/drawer.
- **`Adv-AIFeatures.html`:**
  - Tab switching (`switchTab()`) works across all 6 tools (`analyze`, `draft`, `checklist`, `summary`, `translate`, `ask`), and all 6 panels include advocate-review disclaimers.
  - However, **all 6 panels contain hardcoded static sample data**, and **no action buttons work** (`Select from Case Files`, Dropzone / `Choose File`, `Re-Analyze Document`, `Save to Case`, `Analyze Another`, `Back to Assistant`, `Generate Draft`, `Edit Draft`, `Regenerate`, `Download (.docx)`, `Create Checklist`, `+ Add Item`, `Edit`, `Remove`, `Save Checklist`, `Attach to Case`, `Summarize`, `Take Action`, `Save to Case Docket`, Swap languages, `Clear`, `Translate`, `Copy`, `Copy Response`, `Ask AI`).
  - `Recent AI Work` cards have no click handlers.
  - OCR for scanned documents (planned feature) does not yet have a dedicated control or OCR status indicator in the Analyze Document panel.
  - Fixed `w-64` sidebar + `h-screen overflow-hidden` has no mobile drawer/toggle.

---

## 3. Data, Content & Design Inconsistencies

### 3.1 Conflicting Chamber & Practice Metadata

| Field | Variations Found Across Files |
|---|---|
| **Advocate Name** | `Adv. Ashutosh Vasantrao Minde` (most pages) vs. `Adv. Ashutosh Vasantrao Bhide` (`Resourses.html` `<title>` and Featured Article author) |
| **Firm / Title** | `Adv. Sthirata Law Chambers` (`Home.html`, `About.html`, `Services.html`, `FAQ.html`, `ClientLogin.html`) vs. `Chambers of Adv. Ashutosh Minde` / `Adv. Chambers` |
| **Bar Enrolment No.** | `MAH/0000/2024` (Public pages + `ClientLogin.html`), `MAH/0000/2012` (Client Portal footers), `MAH/2012` (`Client-Appointments.html`), `MAH/2012/9844` (`Client-Payments.html`), `MAH/2012/0942` (Advocate Portal) |
| **Phone Numbers** | `+91 9096282875` (`Home.html`, `Services.html`, `ContactUs.html`), `tel:+912212345678` (`ContactUs.html` CTA button), `+91 20 2553 4100` (`Client-Appointments.html`, `Client-Message.html`) |
| **Office Addresses** | Chakan & Punawale (`Home.html`, `ContactUs.html`) vs. Nariman Point, Mumbai (`ContactUs.html` map card) vs. Chamber No. 4, Civil Court Shivajinagar, Pune (`ClientDashboard.html`, `Client-Appointments.html`) vs. FC Road, Shivajinagar (`Client-Message.html`) |
| **Experience Years** | `5+ Years in Practice` / `5+ Years PQE` (`Home.html`, `About.html`) vs. `over 15 years` (`Services.html`, `FAQ.html`) vs. `since 2020` (`Home.html` footer) vs. `since 2008` (`ContactUs.html` footer) vs. `since 2012` (`Client-Message.html`) |
| **Client & Case IDs** | Rahul Patil is `Client ID: P-204` across all Client Portal pages, but `CL-1024` in Advocate Portal pages; Sale Deed is `Case ID: P-205` in `Client-MyCases.html` vs. `D-118` in `Adv-Cases.html` and `Adv-Clients.html`; Client `My Cases` badge is `2` in `ClientDashboard.html` vs. `3` in other client pages. |

### 3.2 Technical & Styling Inconsistencies

- **Mixed Icon Libraries:** Inline Heroicons SVGs (`ClientDashboard.html`, `Adv-Clients.html`, `Adv-AIFeatures.html`), Phosphor Icons CDN (`Client-Document.html`, `Client-DocumentPreview.html`, `Client-UploadDocument.html`), and Google Material Symbols Outlined (remaining pages).
- **Mixed Font Stacks & Typo:** `Lora` (`ClientDashboard.html`), `Source Serif 4` + `Source Sans 3`, and `Source Serif 4` + `Plus Jakarta Sans` + `Cinzel`. In `Adv-Appointments.html` line 10, the Google Font URL contains a typo: `Source+Serif_4` (underscore instead of `+`), preventing that font weight query from loading properly.
- **Duplicate Font Links:** 11 HTML files (`Home.html`, `About.html`, `Services.html`, `Resourses.html`, `FAQ.html`, `ContactUs.html`, `ClientLogin.html`, `Client-Appointments.html`, `Client-Message.html`, `Client-Payments.html`, `Adv-Cases.html`) load the `Material+Symbols+Outlined` stylesheet twice consecutively in `<head>`.
- **External CDN & Hosted Image Reliance:** Every page depends on `cdn.tailwindcss.com`, Google Fonts, and `lh3.googleusercontent.com/aida-public/...` image URLs at runtime, while `frontend/assets/{css,icons,images,js}` is completely empty. Offline or restricted-network rendering will lose Tailwind styling, icons, fonts, and images.
- **Invalid CSS Property:** `ClientLogin.html` line 161 defines `ring: 0;` inside a raw `<style>` block (invalid CSS property; `ring` is a Tailwind utility, not a standard CSS property).
