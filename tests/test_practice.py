"""Exercise authoritative grading, retries, version boundaries and real Docker checks."""
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from scripts import dashboard, lab_runner, practice


class PracticeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        state = patch.object(lab_runner, "HOME", Path(tmp.name))
        state.start()
        self.addCleanup(state.stop)
        self.client = TestClient(dashboard.app, base_url="http://localhost",
                                 headers={"Origin": "http://localhost", "X-DevOps-Dashboard": "1"})
        self.addCleanup(self.client.close)

    def submit(self, task, choices):
        url = "/api/practice/04/" + task
        rev = self.client.get(url).json()["version"]
        response = self.client.post(url, json={"choices": choices, "version": rev})
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()

    def test_all_levels_and_incidents(self):
        for key, item in lab_runner.catalog().items():
            count = 0
            for task in practice.activities(key):
                if task in practice.LIVE:
                    continue
                rev, bank = practice.load(item["folder"], key, task)
                if task == "incidents":
                    self.assertEqual(len(bank), 5)
                    self.assertTrue(all(q["evidence"] for q in bank))
                else:
                    count += len(bank)
                url = f"/api/practice/{key}/{task}"
                public = self.client.get(url).json()["questions"]
                answers = []
                for shown, q in zip(public, bank, strict=True):
                    self.assertNotIn("answer", shown)
                    self.assertNotIn("explanation", shown)
                    self.assertTrue(shown["hint"] and q["explanation"])
                    self.assertEqual(len(set(q["choices"])), 3)
                    answers.append(q["answer"])
                result = self.client.post(url, json={"version": rev, "choices": answers}).json()
                self.assertTrue(result["passed"])
                self.assertEqual(result["score"], 100)
            self.assertEqual(count, 20 if key == "04" else 3 if key.startswith("M") else 9)

    def test_retries_and_review(self):
        _, bank = practice.load(dashboard.lesson("04"), "04", "incidents")
        answers = [q["answer"] for q in bank]
        wrong = [(x + 1) % 3 for x in answers]
        self.assertTrue(self.submit("incidents", wrong[:1] + answers[1:])["passed"])
        for _ in range(11):
            result = self.submit("incidents", wrong)
            self.assertFalse(result["passed"])
            self.assertEqual(result["score"], 0)
            self.assertIn("answer", result["review"][0])
        stats = self.client.get("/api/course").json()["modules"][3]["practice"]["incidents"]
        self.assertEqual((stats["attempts"], stats["best"], stats["passed"]), (12, 80, 1))
        history = self.client.get("/api/practice/04/incidents").json()["history"]
        self.assertEqual(len(history), 10)
        self.assertEqual(history[0]["score"], 0)

    def test_invalid_inputs_cannot_run_commands_or_forge_scores(self):
        path = "/api/practice/04/exam"
        rev = self.client.get(path).json()["version"]
        self.assertEqual(self.client.get("/api/practice/01/exam").status_code, 404)
        with patch("scripts.pilot.docker") as docker:
            for choices in (["unlisted", "8000", "proxy"], [1], [], ["api"]):
                self.assertEqual(self.client.post(path, json={"version": rev, "choices": choices}).status_code, 422)
            docker.assert_not_called()
        path = "/api/practice/04/beginner"
        rev = self.client.get(path).json()["version"]
        for answers in ([True]*6, [-1]*6, [3]*6, [0]):
            self.assertEqual(self.client.post(path, json={"version": rev, "choices": answers}).status_code, 422)
        self.assertEqual(self.client.post(path, json={"version": rev, "choices": [0]*6, "score": 100}).status_code, 422)
        self.assertEqual(self.client.post(path, json={"version": "old", "choices": [0]*6}).status_code, 409)

    @unittest.skipUnless(os.getenv("TEST_DOCKER") == "1", "run ./devops prepare-offline first")
    def test_pilot(self):
        self.assertTrue(self.submit("lifecycle", ["create", "start", "stop", "rm"])["passed"])
        self.assertFalse(self.submit("routing", ["api", "8080"])["passed"])
        self.assertTrue(self.submit("routing", ["api", "8000"])["passed"])
        self.assertTrue(self.submit("recovery", ["proxy"])["passed"])
        failed = self.submit("exam", ["api", "8000", "both"])
        self.assertEqual(failed["score"], 75)
        self.assertFalse(failed["passed"])
        self.assertTrue(self.submit("exam", ["api", "8000", "proxy"])["passed"])
