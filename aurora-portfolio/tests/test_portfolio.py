import os
import tempfile
import unittest

database = tempfile.TemporaryDirectory()
os.environ["AURORA_DB_PATH"] = os.path.join(database.name, "test.db")
from app import app


class PortfolioTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_projects_and_case_studies(self):
        projects = self.client.get("/api/projects").json
        self.assertEqual(4, len(projects))
        page = self.client.get("/")
        for project in projects:
            self.assertIn(project["source"].encode(), page.data)
            self.assertIn(project["architecture"].encode(), page.data)
        with self.client.get("/static/assets/resume.pdf") as cv:
            self.assertTrue(cv.data.startswith(b"%PDF"))

    def test_contact_and_stats(self):
        before = self.client.get("/api/stats").json["messages"]
        self.assertEqual(400, self.client.post("/api/contact", json={"email": "invalid"}).status_code)
        self.assertTrue(self.client.post("/api/contact", json={
            "name": "Test", "email": "test@example.com", "message": "Hello"
        }).json["ok"])
        self.assertEqual(before + 1, self.client.get("/api/stats").json["messages"])

    def test_chat_and_health(self):
        self.assertEqual(200, self.client.get("/health").status_code)
        reply = self.client.post("/api/chat", json={"text": "projects"}).json["reply"]
        self.assertIn("CodeShare", reply)
        self.assertEqual(400, self.client.post("/api/chat", json=[]).status_code)
