import os
import unittest
from collections import Counter

from scripts import incidents as lab


class IncidentTests(unittest.TestCase):
    def test_library(self):
        self.assertEqual(list(lab.CASES), [f"INC-{i:03}" for i in range(1, 121)])
        self.assertEqual(Counter(row["category"] for row in lab.CASES.values()), {
            "Docker": 10,
            "Linux": 15,
            "Networking and DNS": 15,
            "Git": 5,
            "Continuous integration and delivery": 10,
            "Infrastructure as Code": 10,
            "Kubernetes": 20,
            "Database": 10,
            "Observability": 10,
            "Security configuration": 5,
            "Disaster recovery": 5,
            "Combined production failures": 5,
        })
        for key in lab.CASES:
            with self.subTest(key=key):
                with lab.fixture(key) as (path, _, evidence):
                    self.assertGreater(evidence["failures"], 0)
                    self.assertNotEqual(evidence["history"], evidence["config"])
                self.assertFalse(path.parent.exists())
                lab.replay(key)
                lab.replay(key, True)

    def test_partial_repair_and_unverified_recovery(self):
        name = ["upstream_port"]
        partial = lab.grade("INC-116", name, name, True)
        self.assertGreater(partial["failures"], 0)
        self.assertEqual(partial["score"], 15)
        self.assertEqual(lab.grade("INC-001", name, name, False)["score"], 65)
        self.assertEqual(lab.grade("INC-007", [], [], True)["failures"], 2)

    @unittest.skipUnless(os.getenv("TEST_INCIDENTS"), "requires prepared Docker pilot")
    def test_proxy(self):
        from scripts.incidents.live import exercise
        exercise()
        exercise(True)
