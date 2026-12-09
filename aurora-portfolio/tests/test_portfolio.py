import os
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

temporary = tempfile.TemporaryDirectory()
os.environ["AURORA_DB_PATH"] = str(Path(temporary.name) / "test.db")

from app import app, PROJECTS


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.urls = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.urls.add(attrs[key])


class PortfolioSmoke(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_public_content_and_internal_links(self):
        routes = ["/", *("/work/" + p["slug"] for p in PROJECTS)]
        for route in routes:
            result = self.client.get(route)
            self.assertEqual(result.status_code, 200, route)
            parsed = Links()
            parsed.feed(result.get_data(as_text=True))
            for url in parsed.urls:
                parts = urlsplit(url)
                if parts.scheme or parts.netloc:
                    continue
                target = self.client.get(parts.path or route)
                self.assertEqual(target.status_code, 200, url)
                if parts.fragment:
                    target_links = Links()
                    target_links.feed(target.get_data(as_text=True))
                    self.assertIn(parts.fragment, target_links.ids, url)
                target.close()
            result.close()

    def test_projects_health_and_cv(self):
        self.assertEqual([project["slug"] for project in self.client.get("/api/projects").json], ["clearpage", "codeshare", "the-dusk-table", "campus-connect"])
        self.assertEqual(self.client.get("/health").status_code, 200)
        with self.client.get("/static/assets/david-achimugu-cv.pdf") as cv:
            self.assertEqual(cv.mimetype, "application/pdf")
            self.assertTrue(cv.data.startswith(b"%PDF"))
        for route in ("/work/unknown", "/work/aurora", "/work/r-tntd", "/static/assets/r-tntd-review.webp", "/work/lunora", "/work/canlisweb", "/work/maincanlis", "/work/inventory", "/static/assets/resume.pdf"):
            self.assertEqual(self.client.get(route).status_code, 404)

    def test_existing_portfolio_guide_and_local_contact(self):
        self.assertTrue(self.client.post("/api/chat", json={"text": "skills"}).json["ok"])
        contact = self.client.post("/api/contact", json={"name": "Test", "email": "test@example.invalid", "message": "Fixture"})
        self.assertTrue(contact.json["ok"])

    def test_engineering_content_and_private_source(self):
        home = self.client.get("/").get_data(as_text=True)
        for section in ("about", "journey", "skills", "workflow", "projects", "cv", "contact"):
            self.assertIn(f'id="{section}"', home)
        for project in PROJECTS:
            page = self.client.get("/work/" + project["slug"]).get_data(as_text=True)
            self.assertIn("Architecture", page)
            self.assertIn("Verification", page)
            if project.get("routes"):
                self.assertIn("Routes and API", page)
        self.assertIn("https://extract-text-ten.vercel.app/", home)
        dusk = self.client.get("/work/the-dusk-table").get_data(as_text=True)
        self.assertIn("https://thedusktable.vercel.app/", dusk)
        self.assertNotIn("View source on GitHub", dusk)
        self.assertIn("fictional restaurant", dusk.lower())
