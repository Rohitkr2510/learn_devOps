"""Integration checks for the local runner. No changes to a learner's sessions."""
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from scripts import lab_runner as runner


class RunnerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.env = dict(os.environ, XDG_STATE_HOME=tmp.name)
        self.home = self.base / "learn-devops" / runner.HOME.name
        self.root = self.home / "sessions" / "default"

    def cli(self, *args, code=0):
        result = subprocess.run([sys.executable, str(runner.ROOT / "devops"), *args],
                                cwd=self.base, env=self.env, text=True, timeout=930,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(result.returncode, code, result.stdout)
        return result.stdout

    def test_capacity_and_chaos(self):
        for key, answer, marker in (("M32", "2", "First breach"), ("M33", "3", "Committed 6 | pending 0")):
            self.cli("lab", "start", key)
            self.assertIn("[RETRY]", self.cli("lab", "verify", key, "--choice", "1", code=1))
            self.assertIn(marker, self.cli("lab", "verify", key, "--choice", answer))
            self.cli("lab", "stop", key)
            self.assertFalse(self.root.exists())

    def test_beginner_path(self):
        for index, solution in enumerate("2312312312312312"):
            key = f"M{index:02}"
            with self.subTest(module=key):
                module = runner.catalog()[key]
                if "docker" in module["tools"] and not os.getenv("TEST_DOCKER"):
                    continue
                self.assertEqual(len(module["frames"]), 3)
                self.assertEqual(len(set(module["options"])), 3)
                self.cli("lab", "start", key)
                try:
                    if "docker" not in module["tools"]:
                        wrong = str(int(solution) % 3 + 1)
                        self.assertIn("[RETRY]", self.cli("lab", "verify", key, "--choice", wrong, code=1))
                    result = self.cli("lab", "verify", key, "--choice", solution)
                    self.assertIn("[PASS] Verified " + key, result)
                finally:
                    self.cli("lab", "stop", key)
                self.assertFalse(self.root.exists())

    @unittest.skipUnless(os.getenv("TEST_DELIVERY") == "1", "run ./devops prepare-delivery first")
    def test_delivery(self):
        for key, solution, evidence in [
            ("M16", "2", "Blocked the broken candidate"),
            ("M17", "3", "After recovery 200"),
            ("M18", "1", "Final plan exit 0"),
            ("M19", "2", "changed=0"),
        ]:
            with self.subTest(module=key):
                self.cli("lab", "start", key)
                try:
                    wrong = str(int(solution) % 3 + 1)
                    self.assertIn("[RETRY]", self.cli("lab", "verify", key, "--choice", wrong, code=1))
                    result = self.cli("lab", "verify", key, "--choice", solution)
                    self.assertIn(evidence, result)
                    self.assertIn("[PASS] Verified " + key, result)
                finally:
                    self.cli("lab", "stop", key)
                self.assertFalse(self.root.exists())

    @unittest.skipUnless(os.getenv("TEST_DELIVERY") == "1", "run ./devops prepare-delivery first")
    def test_release_handoff(self):
        result = subprocess.run([sys.executable, "../../scripts/beginner.py", "--release"],
                                cwd=runner.ROOT / "modules/M19-ansible", env=self.env, text=True,
                                timeout=360, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(result.returncode, 0, result.stdout)
        promoted = next(line.split()[1] for line in result.stdout.splitlines() if line.startswith("Promoted "))
        self.assertIn("Deploying " + promoted, result.stdout)
        self.assertIn("Inventory ['web1', 'web2'] Final plan exit 0", result.stdout)
        self.assertEqual(result.stdout.count("changed=0"), 2)
        self.assertIn("[PASS] Delivery rehearsal", result.stdout)

    @unittest.skipUnless(os.getenv("TEST_RECOVERY") == "1", "run ./devops prepare-recovery first")
    def test_recovery_labs(self):
        for key, answer, wrong, proof in [
            ("M28", "2", "3", "CycloneDX library count"),
            ("M29", "1", "2", "Original revoked. Replacement active."),
            ("M30", "3", "2", "Fresh restore matched all rows"),
            ("M31", "2", "1", "Unrecovered records 0"),
        ]:
            with self.subTest(module=key):
                self.cli("lab", "start", key)
                project = "learn-devops-" + json.loads((self.root / ".session.json").read_text())["token"]
                try:
                    rejected = self.cli("lab", "verify", key, "--choice", wrong, code=1)
                    self.assertIn("[RETRY]", rejected)
                    result = self.cli("lab", "verify", key, "--choice", answer)
                    self.assertIn(proof, result)
                    self.assertIn("[PASS] Verified " + key, result)
                    self.assertNotIn("PRIVATE KEY", result + rejected)
                    if key == "M29":
                        self.assertEqual(result.count("Restricted reader denied (403)"), 2)
                finally:
                    self.cli("lab", "stop", key)
                for kind in ("container", "image", "network"):
                    args = ["docker", kind, "ls", "-q", "--filter", "label=learn-devops.recovery=" + project]
                    if kind == "container":
                        args.append("-a")
                    self.assertFalse(subprocess.check_output(args).strip())

    @unittest.skipUnless(os.getenv("TEST_RECOVERY") == "1", "run ./devops prepare-recovery first")
    def test_recovery_reports(self):
        self.assertIn("[PASS] Recovery rehearsal", self.cli("recovery-drill"))
        folder, = (self.home / "evidence").iterdir()
        bill = json.loads((folder / "inventory.cdx.json").read_text())
        result = json.loads((folder / "recovery.json").read_text())
        self.assertEqual(bill["bomFormat"], "CycloneDX")
        self.assertTrue(result["certificate_rotated"] and result["reader_denied"])
        self.assertTrue(result["previous_login_rejected"] and result["replication_verified"])
        self.assertGreater(result["recovery_seconds"], 0)
        self.assertEqual((result["missing_after_restore"], result["unrecovered"], result["verified_rows"]),
                         (1, 0, 3))

    def test_error_budget(self):
        from scripts.observability.budget import assess

        self.assertEqual(assess(100, 2), dict(total=100, slow=2, good_percent=98,
                                             target=99, allowed=1, remaining=-1, decision="hold"))
        self.assertEqual(assess(100, 1)["decision"], "hold")
        self.assertEqual(assess(100, 0)["decision"], "proceed")
        self.assertEqual(assess(199, 1)["allowed"], 1)
        for invalid in ((0, 0), (100, -1), (100, 101), (100, 1, 101)):
            with self.assertRaises(ValueError):
                assess(*invalid)

    @unittest.skipUnless(os.getenv("TEST_OBSERVABILITY") == "1", "run ./devops prepare-observability first")
    def test_observability(self):
        for key, answer in zip(("M24", "M25", "M26", "M27"), "2312", strict=True):
            with self.subTest(module=key):
                self.cli("lab", "start", key)
                try:
                    project = "learn-devops-" + json.loads((self.root / ".session.json").read_text())["token"]
                    output = self.cli("lab", "verify", key, "--choice", answer)
                    report = json.loads(next(line for line in output.splitlines() if line.startswith('{"alert"')))
                    self.assertEqual(report["alert"], ["firing", "cleared"])
                    self.assertEqual(set(report["logs"]), {"api", "proxy"})
                    self.assertGreater(report["before"]["task.lookup"], report["after"]["task.lookup"])
                    self.assertLess(report["budget"]["remaining"], 0)
                    self.assertIn("[PASS] Verified " + key, output)
                finally:
                    self.cli("lab", "stop", key)
                for kind in ("container", "volume", "network"):
                    args = ["docker", kind, "ls", "-q", "--filter", "label=com.docker.compose.project=" + project]
                    if kind == "container":
                        args.append("-a")
                    self.assertFalse(subprocess.check_output(args).strip())

    def test_object_permissions(self):
        self.cli("lab", "start", "M20")
        try:
            for choice in ("1", "2"):
                self.assertIn("[RETRY]", self.cli("lab", "verify", "M20", "--choice", choice, code=1))
            result = self.cli("lab", "verify", "M20", "--choice", "3")
            self.assertIn("reader 200", result)
            self.assertIn("guest 403", result)
        finally:
            self.cli("lab", "stop", "M20")

    @unittest.skipUnless(os.getenv("TEST_CLUSTER") == "1", "run ./devops prepare-cluster first")
    def test_cluster(self):
        for key, choice, proof in [
            ("M21", "2", "Replacement ready"),
            ("M22", "1", "Recovered release rehearsal"),
            ("M23", "3", "Argo CD restored Git under traffic"),
        ]:
            with self.subTest(module=key):
                self.cli("lab", "start", key)
                try:
                    project = "learn-devops-" + json.loads((self.root / ".session.json").read_text())["token"]
                    result = self.cli("lab", "verify", key, "--choice", choice)
                    self.assertIn(proof, result)
                    self.assertIn("[PASS] Verified " + key, result)
                finally:
                    self.cli("lab", "stop", key)
                self.assertFalse(subprocess.check_output([
                    "docker", "ps", "-aq", "--filter", "label=io.x-k8s.kind.cluster=" + project]).strip())

    def test_catalog_and_bad_inputs(self):
        listing = self.cli("modules")
        for key in ("01", "02", "03", "04"):
            self.assertIn(key, listing)
        self.cli("lab", "start", "05", code=1)
        self.cli("lab", "start", "01", "--session", "../outside", code=2)
        self.cli("--timeout", "0", "lab", "start", "01", code=2)
        self.cli("lab", "verify", code=1)

    def test_metadata_limits(self):
        folder = self.base / "modules/01-sample"
        folder.mkdir(parents=True)
        data = json.loads((runner.catalog()["01"]["folder"] / "module.yaml").read_text())
        data["memory_mib"] = -1
        (folder / "module.yaml").write_text(json.dumps(data))
        with mock.patch.object(runner, "ROOT", self.base):
            with self.assertRaisesRegex(ValueError, "memory_mib"):
                runner.catalog()

    def test_refuses_unowned_or_linked_workspaces(self):
        self.root.mkdir(parents=True)
        self.cli("stop", code=1)
        self.root.rmdir()
        self.root.symlink_to(self.base, target_is_directory=True)
        self.cli("stop", code=1)
        self.assertTrue(self.root.is_symlink())

    def test_verify_reset_and_cleanup_are_scoped(self):
        self.cli("lab", "start", "01")
        self.cli("lab", "verify", "01")
        self.cli("lab", "start", "02", "--session", "second")
        self.cli("lab", "verify", "02", code=1)
        self.cli("lab", "start", "01", code=1)
        sample = next(self.root.glob("modules/*/lab/sample_app.log"))
        sample.write_text("broken")
        self.cli("lab", "verify", code=1)
        self.cli("lab", "reset")
        self.cli("lab", "verify")
        self.cli("stop")
        self.cli("lab", "cleanup")
        self.assertFalse(self.root.exists())
        notes = next((self.root.parent / "second").glob("modules/*/sandbox/notes.txt"))
        notes.write_text("user change")
        self.cli("--session", "second", "lab", "verify", code=1)
        self.assertEqual(notes.read_text(), "user change")
        self.cli("lab", "reset", "--session", "second")
        self.cli("--session", "second", "lab", "verify")
        self.cli("stop", "--session", "second")

    def test_timeout_preserves_workspace(self):
        self.cli("lab", "start", "01")
        check = next(self.root.glob("modules/*/verify.sh"))
        check.write_text("sleep 20 & wait")
        self.cli("lab", "verify", "--timeout", "1", code=124)
        self.assertTrue(check.exists())
        self.cli("stop")

    def test_port_conflict(self):
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            sock.listen()
            port = sock.getsockname()[1]
            ports = runner.allocate([port, port])
            self.assertNotIn(port, ports)
            self.assertEqual(len(set(ports)), 2)

    def test_live_proxy(self):
        self.cli("lab", "start", "03")
        try:
            ports = json.loads((self.root / ".session.json").read_text())["ports"]
            self.cli("lab", "verify", "03")
            with socket.create_connection(("127.0.0.1", ports[-1]), timeout=2):
                pass
        finally:
            self.cli("stop")
        for port in ports:
            with self.assertRaises(OSError):
                socket.create_connection(("127.0.0.1", port), timeout=1)

    @unittest.skipUnless(os.getenv("TEST_DOCKER") == "1", "opt in with TEST_DOCKER=1")
    def test_docker_collision_and_timeout(self):
        self.cli("lab", "start", "03")
        try:
            self.cli("--timeout", "1", "--session", "slow", "lab", "start", "04", code=124)
            self.assertFalse((self.root.parent / "slow").exists())
            self.cli("--session", "web", "lab", "start", "04")
            try:
                self.cli("--session", "web", "lab", "verify")
                self.cli("lab", "reset")
                self.cli("--session", "web", "lab", "verify")
                config = next((self.root.parent / "web").glob("modules/*/lab/docker-compose.yml"))
                config.write_text("broken: [")
                self.cli("--session", "web", "lab", "reset")
                self.cli("--session", "web", "lab", "verify")
            finally:
                self.cli("--session", "web", "stop")
        finally:
            self.cli("stop")
