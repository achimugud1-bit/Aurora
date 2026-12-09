# Aurora — David Achimugu portfolio

A responsive Flask portfolio with engineering case studies, source links, a CV, contact form and rule-based portfolio guide. No frontend build or external CDN is required.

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

## Hosted contact

On Vercel, the contact form opens a prefilled email draft and leaves local
analytics disabled. Local runs can store messages in SQLite. The CV is a
static public download.

## Tests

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
a Git preview from the revision being reviewed.
Flask auto-detection runs `app.py` and installs `requirements.txt`.
The platform sets `VERCEL=1`, which uses email contact and leaves SQLite
writes disabled. Verify the preview URL, case study images and CV before
promoting any deployment. The existing production deployment stays in place
until promotion is approved.

## Engineering case studies

The portfolio separates each project’s request flow, storage model, routes,
verification and limitations. The Dusk Table links to the fictional restaurant
demo supplied for review. Its source link is omitted while the repository is
private and the naming review is open.

For Vercel, set the project root to `aurora-portfolio` and the production branch
to `main`. Deploy the intended Git revision and verify the project routes and
CV on the production domain. Hosted contact opens an email draft.
