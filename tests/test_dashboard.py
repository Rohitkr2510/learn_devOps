"""Use temporary SQLite and lab state, never the learner's default session."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from scripts import dashboard, lab_runner


class DashboardTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        base = Path(temp.name)
        self.home = base / "learn-devops" / lab_runner.HOME.name
        for change in (patch.dict(os.environ, XDG_STATE_HOME=str(base)),
                       patch.object(lab_runner, "HOME", self.home)):
            change.start()
            self.addCleanup(change.stop)
        self.client = TestClient(dashboard.app, base_url="http://localhost:8765")
        self.addCleanup(self.client.close)
        self.headers = {"Origin": "http://localhost:8765", "X-DevOps-Dashboard": "1"}

    def post(self, path, **body):
        response = self.client.post("/api/" + path, headers=self.headers, json=body)
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()

    def course(self):
        return self.client.get("/api/course").json()

    def test_incident(self):
        self.assertEqual(len(self.client.get("/api/incidents").json()), 120)
        path = "incidents/INC-001"
        names = ["upstream_port"]
        fields = dict(diagnosis=names, repairs=names, verify=True, cause="port", prevention="probe")
        self.assertEqual(self.post(path, **fields, score=100)["score"], 80)
        self.assertEqual(self.client.get("/api/" + path).json()["previous"]["score"], 80)
        fields["repairs"] = ["unknown"]
        self.assertEqual(self.client.post("/api/" + path, headers=self.headers, json=fields).status_code, 422)

    def test_only_known_lessons_and_local_actions(self):
        catalog = self.course()["modules"]
        self.assertEqual([m["id"] for m in catalog], ["01", "02", "03", "04"] +
                         [f"M{i:02}" for i in range(34)])
        for module in catalog:
            files = self.client.get("/api/content/" + module["id"]).json()
            self.assertIn("## ", files["README.md"])
            self.assertIn('id="nextBtn"', files["slides.html"])
        self.assertEqual(self.client.get("/api/content/99").status_code, 404)
        self.assertEqual(self.client.get("/api/course", headers={"Host": "example.org"}).status_code, 403)
        for headers in ({}, {**self.headers, "Origin": "http://localhost:9000"}):
            self.assertEqual(self.client.post("/api/lab/01/start", headers=headers).status_code, 403)
        self.assertEqual(self.client.post("/api/lab/01/shell", headers=self.headers).status_code, 422)
        self.assertEqual(self.client.post("/api/lab/01/reset", headers=self.headers).status_code, 409)

    def test_course_reader_does_not_reserve_a_write_lock(self):
        with dashboard.database() as reader:
            reader.execute("SELECT theme FROM profile").fetchone()
            self.assertFalse(reader.in_transaction)
            self.post("theme/dark")
        self.assertEqual(self.course()["theme"], "dark")

    def test_resume_theme_and_content_versions(self):
        self.post("theme/dark")
        self.post("position/03", tab="slides", section=3, slide=2, studied=True)
        with TestClient(dashboard.app, base_url="http://localhost") as client:
            course = client.get("/api/course").json()
        self.assertEqual((course["theme"], course["last_module"]), ("dark", "03"))
        position = course["modules"][2]["progress"]
        self.assertEqual((position["tab"], position["section"], position["slide"]), ("slides", 3, 2))
        self.assertTrue(position["studied"])
        self.assertFalse(position["verified"])
        with patch.object(dashboard, "version", return_value="new"):
            self.assertEqual(self.course()["modules"][2]["progress"], {})

    def test_verification_and_cleanup_preserve_progress(self):
        other = self.home / "sessions/default"
        other.mkdir(parents=True)
        (other / "untouched").touch()
        self.post("position/01", tab="lab", studied=True)
        self.assertTrue(self.post("lab/01/start")["passed"])
        with dashboard.database() as db:
            session = self.home / "sessions" / dashboard.workspace(db, "01")
        next(session.glob("modules/*/lab/sample_app.log")).write_text("broken")
        self.assertFalse(self.post("lab/01/verify")["passed"])
        self.assertFalse(self.course()["modules"][0]["progress"]["verified"])
        for action in ("reset", "verify", "reset", "stop"):
            self.assertTrue(self.post("lab/01/" + action)["passed"])
        module = self.course()["modules"][0]
        self.assertTrue(module["progress"]["verified"])
        self.assertTrue(module["progress"]["studied"])
        self.assertFalse(module["active"])
        self.assertTrue((other / "untouched").exists())
        self.assertEqual(len(self.client.get("/api/activity").json()), 6)
