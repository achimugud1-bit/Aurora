# Aurora portfolio

A server-rendered portfolio with technical case studies, an animated Canvas background, a downloadable CV, a contact form and a rule-based portfolio guide.

## Architecture

Flask renders `templates/index.html` with Jinja using project and skill data from `app.py`. CSS, JavaScript, WebP assets and the CV are served from `public/static`. JavaScript handles the mobile menu, reduced motion, Canvas drawing, project-card tilt, chat and contact form. The guide uses keyword rules.

| Endpoint | Role |
| --- | --- |
| GET `/` | Portfolio |
| GET `/api/projects` | Project catalog and source links |
| GET `/api/stats` | Project, skill, visit and message counts |
| POST `/api/contact` | Validate and save a local message |
| POST `/api/chat` | Reply to a question about projects, skills or contact |
| GET `/health` | Liveness response |

On a writable host, Python's SQLite module creates `visits(id, visited_at)` and `messages(id, name, email, message, created_at)`. The message and visit tables are independent. Under `VERCEL=1`, the application skips SQLite initialization and the contact form opens an email draft. The stats API returns null visit and message counts in that mode.

## Run and test

From this directory with Python 3.12:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m flask --app app run
```

Open http://127.0.0.1:5000. Set `AURORA_DB_PATH` to a writable path to override the default local database, `aurora.db`. Local tests use a temporary database.

## Deploy

The public portfolio is at https://aurora-delta-two.vercel.app/. Use this directory as the project root on a Flask-compatible host, with `app.py` as the entry point and `requirements.txt` as its dependency manifest. Use the platform's Vercel mode for email drafts, or use a WSGI host with a persistent disk and point `AURORA_DB_PATH` at that disk for SQLite contact storage. The GitHub workflow runs from the repository root and executes tests in this folder.

SQLite storage requires backups and access controls for contact data. A shared-disk setup, production contact delivery, and performance benchmarks are outside the local verification.
