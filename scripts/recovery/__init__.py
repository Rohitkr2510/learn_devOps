"""Isolated Docker helpers for M28–M31. All resources belong to one launcher session."""
import os
import re
import json
import tempfile
import uuid
from contextlib import chdir
import subprocess
import time
from pathlib import Path

BAO = "openbao/openbao:2.4.4"
TRIVY = "aquasec/trivy:0.65.0"
POSTGRES = "postgres:17-alpine"
APP = "learn-devops-recovery:p09"
LABEL = "learn-devops.recovery"


def prepare():
    from scripts import pilot

    pilot.prepare()
    for image in (BAO, TRIVY, POSTGRES):
        if subprocess.run(["docker", "image", "inspect", image], capture_output=True).returncode:
            docker("pull", image, timeout=600)
    recipe = f"""FROM {pilot.image()}
USER root
RUN pip install --no-cache-dir 'psycopg[binary]==3.2.12'
COPY persistent.py ./app/
USER 10001:10001
CMD ["python","-m","uvicorn","app.persistent:app","--host","0.0.0.0"]
"""
    subprocess.run(["docker", "build", "-t", APP, "-f", "-", "."], cwd=Path(__file__).resolve().parents[2] / "app",
                   input=recipe, text=True, timeout=600, check=True)
    print("[PASS] Recovery tools ready")


def docker(*args, data=None, env=None, strict=True, timeout=90, binary=False):
    result = subprocess.run(["docker", *args], input=data, text=not binary,
                            env=dict(os.environ, **(env or {})), capture_output=True, timeout=timeout)
    if not strict:
        return result
    if result.returncode:
        # Never include command input, certificate responses or credentials in lab history.
        raise SystemExit(f"Docker {args[0]} failed (exit {result.returncode}). Check ./devops prepare-recovery.")
    return result.stdout if binary else result.stdout.strip()


def wait(probe, label):
    deadline = time.monotonic() + 60
    while time.monotonic() < deadline:
        if probe():
            return
        time.sleep(0.5)
    raise SystemExit("Timed out waiting for " + label)


class Lab:
    def __init__(self, project):
        if not re.fullmatch("learn-devops-[a-f0-9]{32}", project):
            raise ValueError("Invalid lab project")
        self.project = project
        self.label = LABEL + "=" + project

    def name(self, role):
        return self.project + "-" + role

    def network(self):
        docker("network", "create", "--internal", "--label", self.label, self.project)

    def launch(self, role, image, *command, network="none", options=(), env=None):
        flags = ["--network", network]
        if network == self.project:
            flags.extend(["--network-alias", role])
        for key in env or {}:
            flags.extend(["--env", key])
        docker("run", "-d", "--name", self.name(role), "--label", self.label, "--pull=never",
               "--memory=512m", "--cpus=1", "--pids-limit=128", *flags, *options, image, *command, env=env)

    def execute(self, role, *command, env=None, **kwargs):
        flags = [s for key in env or {} for s in ("--env", key)]
        return docker("exec", "-i", *flags, self.name(role), *command, env=env, **kwargs)

    def remove(self, role):
        name = self.name(role)
        owner = docker("inspect", "-f", '{{index .Config.Labels "' + LABEL + '"}}', name)
        if owner != self.project:
            raise SystemExit("Refusing to remove a container outside this lab.")
        docker("rm", "-fv", name)

    def cleanup(self):
        for kind in ("container", "network", "image"):
            options = ["-a"] if kind == "container" else []
            items = docker(kind, "ls", *options, "-q", "--filter", "label=" + self.label).split()
            if items:
                docker(kind, "rm", *(["-fv"] if kind == "container" else []), *sorted(set(items)))

def rehearsal(home):
    """Keep reports in learner state and discard credentials, dumps and practice data."""
    from .database import recover, replicate
    from .identity import rotate
    from .inventory import inventory

    def check(condition, message):
        if not condition:
            raise ValueError(message)

    lab = Lab("learn-devops-" + uuid.uuid4().hex)
    replica = Lab("learn-devops-" + uuid.uuid4().hex)
    with tempfile.TemporaryDirectory() as workspace, chdir(workspace):
        try:
            bill = inventory(lab, 2, check)
            rotate(lab, 1, check)
            try:
                replicate(replica, 3, check)
            finally:
                replica.cleanup()
            result = recover(lab, 2, check, image=lab.project + ":repaired")
        finally:
            lab.cleanup()
    folder = home / "evidence" / lab.project
    folder.mkdir(mode=0o700, parents=True)
    (folder / "inventory.cdx.json").write_text(json.dumps(bill, indent=2) + "\n")
    result.update(certificate_rotated=True, reader_denied=True, replication_verified=True)
    (folder / "recovery.json").write_text(json.dumps(result, indent=2) + "\n")
    print("[PASS] Recovery rehearsal. Reports in", folder)
