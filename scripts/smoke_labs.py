"""Run the four beginner labs in disposable copies using the active Python environment."""
import argparse
import json
import os
import shutil
import subprocess
import tempfile
from http.client import HTTPConnection
from pathlib import Path

from verify_tasks import check

ROOT = Path(__file__).resolve().parents[1]


def run(module, script, env):
    subprocess.run(["bash", script], cwd=module, check=True, env=env)


def test_existing_tasks(module, env):
    """Keep a seeded interactive stack alive while checking task isolation and cleanup."""
    project = "learn-devops-mod04-smoke-" + env["SMOKE_SUFFIX"]
    compose = ["docker", "compose", "-p", project, "-f", "lab/docker-compose.yml"]
    env = dict(env, LAB_IMAGE="learn-devops-api:" + project, PROXY_PORT="0")
    try:
        subprocess.run(compose + ["up", "-d", "--build", "--wait", "--wait-timeout", "90"],
                       cwd=module, env=env, check=True)
        address = subprocess.check_output(compose + ["port", "proxy", "8080"],
                                          cwd=module, env=env, text=True)
        port = int(address.strip().rsplit(":", 1)[1])
        client = HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            client.request("POST", "/tasks", '{"title":"keep"}', {"Content-Type": "application/json"})
            seed = json.load(client.getresponse())
            if seed.get("title") != "keep":
                raise RuntimeError("Could not seed an existing task")
        finally:
            client.close()
        check(port)
        check(port)
    finally:
        run(module, "cleanup.sh", env)
        run(module, "cleanup.sh", env)
        if subprocess.run(["docker", "image", "inspect", env["LAB_IMAGE"]],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0:
            subprocess.run(["docker", "image", "rm", env["LAB_IMAGE"]], check=True)
    if subprocess.check_output(compose + ["ps", "-aq"], cwd=module, env=env).strip():
        raise RuntimeError("Smoke containers survived cleanup")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solutions", action="store_true", help="overlay reference files")
    parser.add_argument("--skip-docker", action="store_true", help="run only 01 to 03")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="learn-devops-") as directory:
        root = Path(directory)
        for name in ("app/main.py", "app/__init__.py", "app/requirements.txt",
                     ".dockerignore", "scripts/verify_tasks.py"):
            (root / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / name, root / name)
        for number in range(1, 4 if args.skip_docker else 5):
            source, = (ROOT / "modules").glob(f"{number:02}-*")
            for item in ("README.md", "troubleshooting.md", "slides.html", "verify.sh",
                         "cleanup.sh", "lab", "solution"):
                if not (source / item).exists():
                    raise FileNotFoundError(source / item)
            module = root / "modules" / source.name
            shutil.copytree(source / "lab", module / "lab", ignore=shutil.ignore_patterns("__pycache__"))
            for script in ("verify.sh", "cleanup.sh"):
                shutil.copyfile(source / script, module / script)
            if args.solutions:
                shutil.copytree(source / "solution", module / "solution")
                shutil.copytree(module / "solution", module / "lab", dirs_exist_ok=True)
            env = dict(os.environ, SMOKE_SUFFIX=root.name.removeprefix("learn-devops-"))
            for _ in range(2):
                run(module, "verify.sh", env)
            if number == 4:
                test_existing_tasks(module, env)
            else:
                for _ in range(2):
                    run(module, "cleanup.sh", env)
            if any((module / name).exists() for name in ("sandbox", "backups", ".run")):
                raise RuntimeError(f"Lab left files in {module.name}")
            print(f"[PASS] {source.name} verified twice and cleaned twice", flush=True)


if __name__ == "__main__":
    main()
