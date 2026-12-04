# Aurora — David Achimugu portfolio

A responsive Flask portfolio with an interactive full-page canvas particle network, restrained hover effects, scroll reveals, real project links, a résumé, contact form and rule-based portfolio guide. No frontend build or external CDN is required.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000. On Windows use `.venv\Scripts\activate`.

## Customize

Edit OWNER, PROJECTS and SKILLS in app.py; biography, experience and links in templates/index.html. Replace the assets in static/assets if needed. Project cards use the supplied real website screenshots. Confirm descriptions and public contact information before deployment.

## Contact and deployment

The contact form stores submissions in aurora.db (created at startup); it does not send email. The assistant is rule-based, not an external AI. For public deployment, use a production WSGI server, persistent storage, HTTPS, rate limiting, spam prevention and a private process to retrieve submissions. Do not publish the SQLite database. The included CV contains personal contact information; review before publicly hosting it.

## Aurora edition
The fixed canvas spans every section and responds to pointer movement with sharp connecting lines and gently attracted particles. Pause motion or use your operating system reduced-motion preference. No external runtime dependencies were added.

## Final interaction refinement
Particles drift about 32% faster and translate vertically with document scrolling, wrapping seamlessly. A precise dot-and-ring mouse cursor expands over controls; touch, text-entry and reduced-motion users retain native cursors.

## Vercel deployment
Run `npx vercel@latest --prod` in this folder, or import this folder as a Git repository into Vercel. Use Flask auto-detection and default build/output settings. Static assets live in public/static. On Vercel the contact form opens a prefilled email draft; it does not store messages or send automatically. Local SQLite remains available when running python app.py outside Vercel. Visit analytics are disabled on Vercel. Review the public résumé for private information before deploying.
