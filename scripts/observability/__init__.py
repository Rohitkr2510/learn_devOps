"""Bring up an isolated monitoring stack and remove only its project."""
import json
import os
from pathlib import Path
import re
import secrets
import subprocess
import uuid

HERE = Path(__file__).resolve().parent


def compose(project, *args, viewer=False, timeout=120):
    if not re.fullmatch("learn-devops-[a-f0-9]{32}", project):
        raise ValueError("Invalid practice project")
    command = ["docker", "compose", "-p", project, "-f", "compose.yaml"]
    if viewer:
        command.extend(["-f", "viewer.yaml"])
    env = dict(os.environ, PRACTICE_ADMIN=secrets.token_urlsafe(32))
    result = subprocess.run([*command, *args], cwd=HERE, env=env, text=True, capture_output=True,
                            timeout=timeout)
    if result.returncode:
        raise ValueError((result.stderr or result.stdout)[-1200:])
    return result.stdout.strip()


def prepare():
    from scripts import pilot

    pilot.prepare()
    images = compose("learn-devops-" + uuid.uuid4().hex, "config", "--images")
    for name in sorted(set(images.splitlines())):
        if name == "learn-devops-observe:p08":
            continue
        if subprocess.run(["docker", "image", "inspect", name], capture_output=True).returncode:
            subprocess.run(["docker", "pull", name], check=True, timeout=900)
    subprocess.run(["docker", "build", "--build-arg", "BASE_IMAGE=" + pilot.image(),
                    "-f", "build", "-t", "learn-devops-observe:p08", "."], cwd=HERE, check=True, timeout=600)
    print("[PASS] Observability tools ready")


def cleanup(project, viewer=False):
    compose(project, "down", "-v", "--timeout", "4", viewer=viewer)


def incident(project, viewer=False):
    try:
        print("Starting isolated telemetry services", flush=True)
        compose(project, "up", "-d", "--no-build", "--pull", "never", viewer=viewer)
        if viewer:
            address = compose(project, "port", "grafana", "3000", viewer=True)
            print(f"Open http://{address}/d/task-incident/tasks when Grafana starts", flush=True)
        report = compose(project, "exec", "-T", "proxy", "python", "drill.py", timeout=360, viewer=viewer)
        print(report, flush=True)
        if viewer:
            try:
                input("Press Enter to remove this practice stack. ")
            except EOFError:
                pass
        return json.loads(report.splitlines()[-1])
    finally:
        cleanup(project, viewer)


def observe():
    incident("learn-devops-" + uuid.uuid4().hex, viewer=True)
