"""Case studies cleared for the portfolio review."""

PROJECTS = [
    {
        "id": 1, "slug": "campus-connect", "title": "Abuja Campus Connect",
        "label": "Student platform", "readiness": "Deployment-ready with improvements",
        "desc": "Find campus events and study groups, share study notes and manage event tickets.",
        "tech": ["Python", "Flask", "SQLite", "pytest"],
        "source": "https://github.com/achimugud1-bit/abuja_campus_connect",
        "capture": "Local Campus Connect fixture, revision efe05e2.",
        "demo": "https://abuja-campus-connect.vercel.app/",
        "demo_label": "Open the published campus demo",
        "image": "campus-review.webp", "alt": "Abuja Campus Connect landing page with links for students",
        "implementation": "Flask handles account, event, group and note workflows. SQLite stores application state. A single write transaction protects the last seat when multiple students check out.",
        "decision": "Keep the database and attachments on the same persistent volume. Stop writers before copying, then check the restored application with a test account.",
        "evidence": "68 local tests passed, including password revocation, file validation, concurrent seat reservations, mock payment failures and backup restoration.",
        "limits": "The public demo precedes these review changes. Tests use simulated or mocked payments. Live payments and hosted persistence still need verification.",
    },
    {
        "id": 2, "slug": "clearpage", "title": "Clearpage",
        "label": "Document workspace", "readiness": "Functional prototype",
        "desc": "Upload document images, review extracted text and export the result.",
        "tech": ["Node.js", "JavaScript", "HTML", "CSS"],
        "source": "https://github.com/achimugud1-bit/extract-text",
        "capture": "Local scripted OCR result, revision 837ff16.",
        "image": "clearpage-review.webp", "alt": "Clearpage beside its transcription of a synthetic workshop notice",
        "implementation": "The Node server validates images and forwards OCR requests to Groq. An optional OpenAI adapter handles questions about extracted text.",
        "decision": "Bound active requests and timeouts. Retain the first transcript if the verification pass fails or returns an incomplete response.",
        "evidence": "Six mocked API tests passed. A browser run extracted the expected text from a synthetic workshop image using the scripted demo.",
        "limits": "The screenshot shows a local scripted demo. Model accuracy and live provider reliability still need evaluation.",
    },
    {
        "id": 4, "slug": "codeshare", "title": "CodeShare",
        "label": "Developer tool", "readiness": "Functional prototype",
        "desc": "Save local snippets, highlight code and share small snippets as editable drafts.",
        "tech": ["Python", "Flask", "JavaScript"],
        "source": "https://github.com/achimugud1-bit/codeshare",
        "capture": "Local browser sharing test, revision 3df5941.",
        "image": "codeshare-review.webp", "alt": "CodeShare editor showing a temperature conversion snippet opened from a link",
        "implementation": "The editor stores snippets in the current browser. A self-contained URL fragment opens a copy of a small snippet in another browser.",
        "decision": "Sharing does not require a database or send snippet content to the server. The receiving browser opens a draft without running it or adding it to the library.",
        "evidence": "Two API tests and eight language detection tests passed locally. Chromium identified the JavaScript sample and opened an exact draft from a copied link in a fresh browser context.",
        "limits": "Use only code you have permission to share. Large snippets use download. The legacy public API is a bounded, temporary library.",
    },
    {
        "id": 6,
        "slug": "aurora",
        "title": "Aurora",
        "label": "Engineering portfolio",
        "readiness": "Deployment-ready with improvements",
        "desc": "A Flask portfolio with project case studies, a downloadable CV and accessible navigation.",
        "tech": ["Python", "Flask", "Jinja", "SQLite", "JavaScript"],
        "source": "https://github.com/achimugud1-bit/Aurora",
        "demo": "https://aurora-delta-two.vercel.app/",
        "demo_label": "Open the currently published version",
        "image": "aurora-review.webp", "alt": "Aurora’s cream editorial portfolio home page",
        "capture": "Local browser screenshot of the earlier editorial release.",
        "implementation": "Flask renders the pages and serves project metadata and the CV. A separate case-study template keeps portfolio content apart from routing. The local contact form stores messages in SQLite.",
        "decision": "Use a single-column work list and plain navigation. Keep contact on the hosted version through email because its local filesystem cannot provide durable storage.",
        "evidence": "Local smoke tests cover routes, navigation links, the CV download, and the local contact form and portfolio guide.",
        "limits": "The published site is the earlier version. Check Vercel’s source revision before treating the live site as current.",
    },
]

PROJECTS.insert(3, {
    "id": 5, "slug": "the-dusk-table", "title": "The Dusk Table",
    "label": "Independent frontend project", "readiness": "Fictional concept and reservation demo",
    "desc": "A nine-page fictional restaurant website with sample menus, a gallery and a browser-only seating demonstration.",
    "tech": ["HTML", "CSS", "JavaScript", "Node.js"],
    "demo": "https://thedusktable.vercel.app/", "demo_label": "Open the fictional restaurant demo",
    "image": "dusk-review.webp", "alt": "The Dusk Table homepage with the fictional dining room and editorial introduction",
    "capture": "Local Chromium screenshot of the reviewed application. The restaurant imagery was generated for the concept.",
    "implementation": "A dependency-free Node.js build generates nine static pages. Browser JavaScript controls the mobile navigation, gallery and sample seating flow.",
    "decision": "Keep demo state in memory and make sample availability deterministic. A full seating shows an explanation and lets the visitor retry.",
    "evidence": "Five reservation unit tests passed. A Chromium run checked all nine pages at six widths, including keyboard navigation, gallery focus and reservation recovery.",
    "limits": "There is no operating restaurant, real availability, payment collection or booking backend. The source repository remains private and naming review is outstanding.",
})

CASE_DETAILS = {
    "campus-connect": {
        "flow": ("Browser dashboard", "Flask routes and session checks", "SQLite and private file storage"),
        "sections": [
            ("Data model", "Users own events, groups and notes through user_id. event_rsvps links users to events, and group_members links users to groups. Both join tables use unique pairs. tickets records user and event IDs, unique payment references and ticket codes, amount, provider and status."),
            ("Authentication and persistence", "Registration stores a password hash. Login establishes a session, and protected routes check the current account before allowing writes. The locally tested backup and restoration flow covers the database and attachments on the same data volume."),
            ("Checkout trade-off", "SQLite fits a single persistent instance. A checkout transaction checks capacity before creating a reservation. Demo checkout and mocked provider tests cover the payment boundary. A multi-instance deployment would need shared durable storage and a new concurrency review."),
        ],
        "routes": [
            ("POST /api/register and POST /api/login", "Create an account or establish a session."),
            ("GET /api/events and POST /api/events", "List events or publish an event as a signed-in user."),
            ("POST /api/events/<event_id>/checkout", "Check access and capacity and create a demo or provider checkout."),
            ("POST /api/payments/webhook", "Handle provider payment notifications and verify ticket payment."),
        ],
        "relationship": "users 1 to many events · users many to many events through event_rsvps · users many to many groups through group_members",
    },
    "clearpage": {
        "flow": ("Image and editor state in the browser", "Node.js HTTP validation", "Groq or optional OpenAI provider"),
        "sections": [
            ("Document editing", "The browser holds the uploaded pages and edited text during the session. Users can reorder pages, correct the transcription and download a plain-text export. The app has no database or account system."),
            ("Provider boundary", "The server checks body size, image format and credentials before forwarding a request. Timeouts and a concurrency limit bound the work. Errors return a recoverable message without echoing the provider credential."),
            ("Verification and next step", "Mocked tests cover malformed input, rejected requests, timeouts and provider errors. A controlled live OCR evaluation is still needed to measure transcription accuracy across document types."),
        ],
        "routes": [("POST /api/ocr", "Validate a document image and request a transcription from Groq."),
                   ("POST /api/assist", "Forward bounded text to the optional OpenAI writing assistant.")],
    },
    "codeshare": {
        "flow": ("Editor and language detection", "Browser localStorage", "Share link fragment opens an editable draft"),
        "sections": [
            ("Storage and sharing", "The editor library persists in localStorage for the current origin. Shared drafts carry the snippet in the URL fragment, which the browser does not send as part of the HTTP request. Anyone who receives the link can read its content."),
            ("Server boundary", "Flask serves the editor and compressor. The legacy API keeps its own temporary in-memory list. It is separate from the editor library and has no durable database or account system."),
            ("Verification and next step", "Tests cover API input bounds and the browser detector’s handling of code inside quoted strings. The browser check opened a shared draft in a fresh context. Cross-device persistence would require a separately designed storage and permission model."),
        ],
        "routes": [("GET / and GET /compressor", "Serve the snippet editor and image compressor."),
                   ("POST /api/detect and POST /api/highlight", "Run the legacy detection and highlighting endpoints."),
                   ("GET /api/snippets and POST /api/snippets", "List or add snippets in the temporary server library.")],
    },
    "the-dusk-table": {
        "flow": ("Node.js build", "Static HTML and CSS at the host", "Browser-side gallery and reservation demo"),
        "sections": [
            ("Frontend architecture", "Rendering happens at build time. The browser loads static pages and small JavaScript modules. The gallery returns keyboard focus to its opener when it closes."),
            ("Demo data and validation", "The demo checks date, party size and sample seating. Loading, full seating and confirmation stay in the browser. There are no API endpoints, accounts, database tables or identifying reservation fields."),
            ("Hosting", "The build writes to dist using npm run build. The static deployment configuration needs no environment variables. The public link opens the demo only."),
        ],
    },
    "aurora": {
        "flow": ("Browser request", "Flask route", "Jinja template and project data"),
        "sections": [
            ("Content and storage", "Project records live in Python and feed the homepage, case-study pages and JSON project endpoint. Local SQLite has two independent tables: messages stores contact details and text, and visits records timestamps. Neither table references the project catalogue."),
            ("Hosted contact", "Hosted mode opens a local email draft and disables SQLite writes. The local API bounds contact fields and inserts with query parameters. The portfolio guide selects a response from rules and does not call an AI provider."),
            ("Deployment", "The Flask app lives under aurora-portfolio. The Vercel project should track main with that root directory. Check the deployed source revision and PDF route before sharing the production URL."),
        ],
        "routes": [("GET /work/<slug>", "Render a project case study, or return 404 for an unknown slug."),
                   ("GET /api/projects and GET /api/stats", "Expose the portfolio catalogue and environment-dependent counters."),
                   ("POST /api/contact and POST /api/chat", "Accept local contact messages and return rule-based guide replies."),
                   ("GET /health", "Report application health.")],
    },
}

for project in PROJECTS:
    project.update(CASE_DETAILS[project["slug"]])
