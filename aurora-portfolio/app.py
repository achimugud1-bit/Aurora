"""
AURORA — Interactive 3D Portfolio Universe
Full-Stack Portfolio | HTML + CSS + JS + Python (Flask)

Run:  python app.py
Open: http://127.0.0.1:5000
"""
from flask import Flask, render_template, request, jsonify, abort
import sqlite3
import os
from datetime import datetime
from projects import PROJECTS

app = Flask(__name__, static_folder="public/static", static_url_path="/static")
app.config["MAX_CONTENT_LENGTH"] = 32 * 1024
ON_VERCEL = os.environ.get("VERCEL") == "1"
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("AURORA_DB_PATH", os.path.join(BASE_DIR, "aurora.db"))

# ------------------------------------------------------------------
# DATABASE (SQLite — lightweight, no setup needed)
# ------------------------------------------------------------------
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS visits (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            visited_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

if not ON_VERCEL:
    init_db()

# ------------------------------------------------------------------
# DATA — Edit these to personalise your portfolio in 2 minutes!
# ------------------------------------------------------------------
OWNER = {"name": "David Achimugu", "role": "Software Engineer", "location": "Abuja, Nigeria"}
SKILLS = [{"name": name} for name in ("Python", "Flask", "JavaScript", "SQL", "SQLite", "Git")]

def aurora_reply(text):
    t = text.lower().strip()
    if any(w in t for w in ["skill", "stack", "language", "tech"]):
        return "David's skills include " + ", ".join(s["name"] for s in SKILLS) + "."
    if any(w in t for w in ["project", "work", "portfolio"]):
        return "Explore " + ", ".join(p["title"] for p in PROJECTS) + " in Selected work. Case studies include source and demo status."
    if any(w in t for w in ["hire", "contact", "email", "intern", "job"]):
        return "You can contact David using the form or email achimugud1@gmail.com."
    return "I'm a rule-based portfolio guide. Ask about David's skills, projects or contact details."

# ------------------------------------------------------------------
# ROUTES
# ------------------------------------------------------------------
@app.route("/")
def home():
    # Track visit
    try:
        if ON_VERCEL:
            raise RuntimeError("Local analytics disabled on Vercel")
        conn = sqlite3.connect(DB_PATH)
        conn.execute("INSERT INTO visits (visited_at) VALUES (?)", (datetime.now().isoformat(),))
        conn.commit()
        conn.close()
    except Exception:
        pass
    return render_template("index.html", owner=OWNER, projects=PROJECTS, skills=SKILLS, on_vercel=ON_VERCEL)


@app.route("/work/<slug>")
def case_study(slug):
    project = next((project for project in PROJECTS if project["slug"] == slug), None)
    if project is None:
        abort(404)
    return render_template("case_study.html", project=project)


@app.route("/api/projects")
def api_projects():
    return jsonify(PROJECTS)


@app.route("/api/stats")
def api_stats():
    if ON_VERCEL:
        return jsonify({"visits": None, "messages": None, "projects": len(PROJECTS), "skills": len(SKILLS)})
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT COUNT(*) FROM visits")
        visits = c.fetchone()[0]
        c.execute("SELECT COUNT(*) FROM messages")
        messages = c.fetchone()[0]
        conn.close()
    except Exception:
        visits, messages = 0, 0
    return jsonify({"visits": visits, "messages": messages, "projects": len(PROJECTS), "skills": len(SKILLS)})


@app.route("/api/contact", methods=["POST"])
def api_contact():
    if ON_VERCEL:
        return jsonify({"ok": False, "error": "Please use the email contact option."}), 503
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"ok": False, "error": "Invalid request"}), 400
    name = str(data.get("name") or "").strip()
    email = str(data.get("email") or "").strip()
    message = str(data.get("message") or "").strip()

    if not name or not email or not message or len(name)>120 or len(email)>254 or len(message)>5000:
        return jsonify({"ok": False, "error": "Please fill in all fields."}), 400
    if "@" not in email:
        return jsonify({"ok": False, "error": "Please enter a valid email."}), 400

    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute(
            "INSERT INTO messages (name, email, message, created_at) VALUES (?, ?, ?, ?)",
            (name, email, message, datetime.now().isoformat()),
        )
        conn.commit()
        conn.close()
    except Exception as e:
        return jsonify({"ok": False, "error": "Unable to save your message."}), 500

    return jsonify({"ok": True, "message": f"Thank you, {name}. Your message has been saved."})


@app.route("/api/chat", methods=["POST"])
def api_chat():
    data = request.get_json(silent=True) or {}
    if not isinstance(data, dict):
        return jsonify({"ok": False, "error": "Invalid request"}), 400
    text = str(data.get("text") or "").strip()
    if not text or len(text) > 1000:
        return jsonify({"ok": False, "error": "Enter a message of up to 1,000 characters."}), 400
    reply = aurora_reply(text)
    return jsonify({"ok": True, "reply": reply})


@app.route("/health")
def health():
    return jsonify({"status": "AURORA is alive", "owner": OWNER["name"], "time": datetime.now().isoformat()})


if __name__ == "__main__":
    print("\n" + "=" * 55)
    print("  AURORA — 3D Portfolio Universe")
    print("  Open:  http://127.0.0.1:5000")
    print("  Press CTRL+C to stop")
    print("=" * 55 + "\n")
    app.run(host="0.0.0.0", port=5000, debug=False)
