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
    for tag in ("large", "small", "tasks", "stable", "broken", "candidate", "fault"):
        name = f"{PROJECT}:{tag}"
        if run("docker", "image", "ls", "-q", name):
            run("docker", "image", "rm", name)


if __name__ == "__main__":
    recovery_lab = None
    if LAB.parent.name[:3] in ("M28", "M29", "M30", "M31"):
        sys.path.insert(0, str(ROOT))
        from scripts.recovery import Lab
        recovery_lab = Lab(PROJECT)
        if sys.argv[1:] == ["cleanup"] and "PROJECT" in os.environ:
            recovery_lab.cleanup()
    if LAB.parent.name[:3] in ("M24", "M25", "M26", "M27"):
        sys.path.insert(0, str(ROOT))
        if sys.argv[1:] == ["cleanup"] and "PROJECT" in os.environ:
            from scripts.observability import cleanup as stop_observability
            stop_observability(PROJECT)
    if LAB.parent.name[:3] in ("M21", "M22", "M23"):
        sys.path.insert(0, str(ROOT))
        if sys.argv[1:] == ["cleanup"] and "PROJECT" in os.environ:
            from scripts.cluster import remove
            remove(PROJECT)
    docker = LAB.parent.name[:3] in ("M10", "M14", "M15", "M16", "M17", "M18", "M19")
    if sys.argv[1:] == ["cleanup"]:
        if docker and "PROJECT" in os.environ:
            cleanup()
        sys.exit()
    release_drill = sys.argv[1:] == ["--release"] and LAB.parent.name == "M19-ansible"
    check(release_drill or sys.argv[1:] in (["1"], ["2"], ["3"]), "Supply choice 1, 2 or 3.")
    if docker:
        sys.path.insert(0, str(ROOT))
        if "BASE_IMAGE" not in os.environ:
            from scripts.pilot import image
            os.environ["BASE_IMAGE"] = image()
        if LAB.parent.name[:3] in ("M16", "M17", "M18", "M19"):
            from scripts.delivery import ANSIBLE, DATABASE, TOFU, release
            api = release(os.environ["BASE_IMAGE"])
            needed = {"M16": [api], "M17": [api, DATABASE], "M18": [TOFU], "M19": [ANSIBLE]}
            images = [api, DATABASE, TOFU, ANSIBLE] if release_drill else needed[LAB.parent.name[:3]]
            for image_name in images:
                check(run("docker", "image", "ls", "-q", image_name), "Run ./devops prepare-delivery first.")
        else:
            check(run("docker", "image", "ls", "-q", os.environ["BASE_IMAGE"]),
                  "Run ./devops prepare-offline from the repository first.")
    with tempfile.TemporaryDirectory() as work:
        os.chdir(work)
        try:
            if release_drill:
                # Carry artifacts only within this temporary project.
                artifacts = {}
                for folder, answer in (("M16-integration", 2), ("M17-rollback", 3),
                                       ("M18-opentofu", 1), ("M19-ansible", 2)):
                    LAB = ROOT / "modules" / folder / "lab"
                    print("Checking", folder, flush=True)
                    runpy.run_path(str(LAB / "run.py"), init_globals={"choice": answer, "artifacts": artifacts})
            else:
                runpy.run_path(str(LAB / "run.py"), init_globals={"choice": int(sys.argv[1]), "artifacts": {}})
        finally:
            if recovery_lab:
                recovery_lab.cleanup()
            if docker:
                cleanup()
    print("[PASS]", "Delivery rehearsal" if release_drill else LAB.parent.name[:3])
