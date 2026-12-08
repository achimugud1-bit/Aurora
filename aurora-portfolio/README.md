# Aurora — David Achimugu portfolio

A responsive Flask portfolio with an optional background motion, engineering case studies, source links, a CV, contact form and rule-based portfolio guide. No frontend build or external CDN is required.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. On Windows use `.venv\Scripts\activate`.

## Customize

Edit OWNER, PROJECTS and SKILLS in app.py; biography, experience and links in templates/index.html. Replace the assets in static/assets if needed. Add a screenshot only when the project is cleared for portfolio use. Confirm descriptions and public contact information before deployment.

## Contact and deployment

The contact form stores submissions in aurora.db (created at startup); it does not send email. The assistant is rule-based, not an external AI. For public deployment, use a production WSGI server, persistent storage, HTTPS, rate limiting, spam prevention and a private process to retrieve submissions. Do not publish the SQLite database. Review the contact links in the CV before publishing.

## Background motion
The fixed canvas spans every section and responds to pointer movement with sharp connecting lines and gently attracted particles. Pause motion or use your operating system reduced-motion preference. No external runtime dependencies were added.

## Motion controls
Motion is paused by default. Visitors can enable it with the motion button. The interface uses the native pointer.

## Vercel deployment
Run `npx vercel@latest --prod` in this folder, or import this folder as a Git repository into Vercel. Use Flask auto-detection and default build/output settings. Static assets live in public/static. On Vercel the contact form opens a prefilled email draft; it does not store messages or send automatically. Local SQLite remains available when running python app.py outside Vercel. Visit analytics are disabled on Vercel. Review the public résumé for private information before deploying.

## Review branch

Run `python -m unittest discover -s tests -v` after installing Flask. The smoke
tests verify case-study routes, anchors, local assets, PDF delivery and the local
contact/guide features. External links are reviewed separately so their
availability does not make local tests flaky.

The downloadable CV source is `scripts/build_cv.py`. Install ReportLab in a
development environment to regenerate it. Confirm the official employment title
and any additions to employer experience before publishing. Current copy uses
the title shown on the supplied LinkedIn Experience screenshot.

## Vercel preview review

Use the existing Aurora Vercel project and its `aurora-portfolio` root. Prepare
a Git preview from `portfolio/release-review` after publication approval.
Flask auto-detection runs `app.py` and installs `requirements.txt`.
The platform sets `VERCEL=1`, which uses email contact and leaves SQLite
writes disabled. Verify the preview URL, case study images and CV before
promoting any deployment. The existing production deployment stays in place
until promotion is approved.
