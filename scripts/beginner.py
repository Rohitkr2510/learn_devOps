"""Shared boundaries for the beginner exercises. Run via the module verify.sh."""
import os
import re
import runpy
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LAB = Path.cwd() / "lab"
PROJECT = os.environ.get("PROJECT", "learn-devops-" + uuid.uuid4().hex)
if not re.fullmatch("learn-devops-[a-f0-9]{32}", PROJECT):
    raise SystemExit("Invalid practice project")


def check(condition, hint):
    if not condition:
        raise SystemExit("[RETRY] " + hint)


def run(*args, ok=True, **kwargs):
    result = subprocess.run(args, text=True, stdout=subprocess.PIPE, timeout=60, **kwargs)
    if ok:
        result.check_returncode()
    return result.stdout.strip() if ok else result


def compose(*args):
    return run("docker", "compose", "-p", PROJECT, "-f", "compose.json", *args)


def cleanup():
    # Only resources assigned to this session. Also usable after an interrupted run.
    for kind, label in (("container", "com.docker.compose.project"),
                        ("network", "com.docker.compose.project"),
                        ("volume", "com.docker.compose.project")):
        ids = run("docker", kind, "ls", "-q", *(["-a"] if kind == "container" else []), "--filter", f"label={label}={PROJECT}").split()
        if ids:
            run("docker", kind, "rm", *(["-f"] if kind == "container" else []), *ids)
    for tag in ("large", "small", "tasks"):
        name = f"{PROJECT}:{tag}"
        if run("docker", "image", "ls", "-q", name):
            run("docker", "image", "rm", name)


if __name__ == "__main__":
    docker = LAB.parent.name[:3] in ("M10", "M14", "M15")
    if sys.argv[1:] == ["cleanup"]:
        if docker and "PROJECT" in os.environ:
            cleanup()
        sys.exit()
    check(sys.argv[1:] in (["1"], ["2"], ["3"]), "Supply choice 1, 2 or 3.")
    if docker:
        sys.path.insert(0, str(ROOT))
        if "BASE_IMAGE" not in os.environ:
            from scripts.pilot import image
            os.environ["BASE_IMAGE"] = image()
        check(run("docker", "image", "ls", "-q", os.environ["BASE_IMAGE"]),
              "Run ./devops prepare-offline from the repository first.")
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        try:
            runpy.run_path(str(LAB / "run.py"), init_globals={"choice": int(sys.argv[1])})
        finally:
            if docker:
                cleanup()
    print("[PASS]", LAB.parent.name[:3])
