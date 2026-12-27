"""Use private learning records even for the full offline exam rehearsal."""
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import assessment as exams, incidents, lab_runner as runner


class Exams(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        home = patch.object(runner, "HOME", Path(temp.name))
        home.start()
        self.addCleanup(home.stop)
        self.modules = runner.catalog()

    def attempt(self, key, choice, **changes):
        meta = self.modules[key]
        form, expected, incident, actions = exams.paper(key, meta)
        names = [r["key"] for r in incidents.parts(incident)]
        answers = dict(expected, diagnosis=names, repair=[actions[n] for n in names],
                       practical=meta["options"][int(choice)-1])
        answers.update(changes)
        return exams.submit(key, form["version"], answers)

    def test_all_scores(self):
        self.assertEqual(len(exams.TASKS), 36)
        choices = "2312312312312312" + "2312" + "3213" + "2312" + "2132" + "2321"
        live = os.getenv("TEST_ALL_EXAMS") == "1"
        for key, choice in zip(exams.KEYS, choices, strict=True):
            with self.subTest(module=key):
                if live:
                    result = self.attempt(key, choice)
                else:
                    with patch.object(exams, "practical", return_value=True):
                        result = self.attempt(key, choice)
                self.assertEqual(result["score"], 100)
                self.assertTrue(result["passed"])
        self.assertTrue(all(row["passed"] for row in exams.progress().values()))

    def test_gates(self):
        with patch.object(exams, "practical", return_value=True):
            self.assertFalse(self.attempt("M35", 1, diagnosis=[])["passed"])
            self.assertEqual(self.attempt("M00", 2, configuration="wrong")["score"], 85)
            self.assertFalse(self.attempt("M00", 2, configuration="", explanation=exams.TASKS[0].split("|")[-1])["passed"])
        with patch.object(exams, "practical", return_value=False):
            self.assertFalse(self.attempt("M35", 1)["passed"])
        self.assertEqual(exams.progress()["M35"]["attempts"], 2)
        with patch.object(exams, "practical", return_value=True), patch.object(
                incidents, "grade", return_value=dict(score=80, intact=False)):
            self.assertFalse(self.attempt("M35", 1)["passed"])

    def test_reject_stale_exam(self):
        with self.assertRaisesRegex(ValueError, "Exam changed"):
            exams.submit("M00", "stale", {})

    def test_local_services(self):
        for key, choice in (("M34", 2), ("M35", 1)):
            self.assertTrue(self.attempt(key, choice)["passed"])
            self.assertFalse(list((runner.HOME / "sessions").iterdir()))
