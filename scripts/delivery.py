"""Build the P06 tool cache separately from the beginner path."""
import os
from pathlib import Path
import subprocess

TOFU = "ghcr.io/opentofu/opentofu:1.10.6"
ANSIBLE = "learn-devops-tools:ansible-2.19.3"
DATABASE = "postgres:17-alpine"


def release(base):
    return base + "-delivery-v1"


def prepare():
    from scripts import pilot

    pilot.prepare()
    base = pilot.image()
    for name in (TOFU, DATABASE):
        if subprocess.run(["docker", "image", "inspect", name], capture_output=True).returncode:
            subprocess.run(["docker", "pull", name], check=True, timeout=300)
    for tag, packages in [(ANSIBLE, "ansible-core==2.19.3"),
                          (release(base), "psycopg[binary]==3.2.12 httpx==0.29.0")]:
        recipe = f"""FROM {base}
USER root
RUN pip install --no-cache-dir {packages}
ENV HOME=/tmp
USER 10001:10001
"""
        subprocess.run(["docker", "build", "-t", tag, "-"], input=recipe, text=True,
                       check=True, timeout=360)
    print("[PASS] Delivery tools ready")

def isolated(project):
    return ["docker", "run", "--pull=never", "--network=none", "--cpus=1", "--memory=512m",
            "--pids-limit=128", "--label", f"com.docker.compose.project={project}"]


def machine(project, image, host, *files):
    from __main__ import run

    name = project + "-" + host
    run(*isolated(project), "-d", "--name", name, "--workdir", "/tmp",
        "--entrypoint", "sleep", image, "600")
    for path in files:
        run("docker", "cp", str(path), f"{name}:/tmp/{path.name}")

    def execute(*args, **kwargs):
        return run("docker", "exec", name, *args, **kwargs)

    return execute


def build(root, project, version):
    """Package the actual task service, injecting faults only in a disposable copy."""
    from __main__ import run

    source = (root / "app/persistent.py").read_text()
    if version == "broken":
        source = source.replace("status_code=201", "status_code=200")
    elif version == "fault":
        source = source.replace("def tasks():", """def tasks():
    from fastapi import HTTPException
    raise HTTPException(status_code=503, detail="Practice outage")""")
    Path("persistent.py").write_text(source)
    base = release(os.environ["BASE_IMAGE"])
    Path("Dockerfile").write_text(f"FROM {base}\nCOPY persistent.py /app/app/\n")
    name = project + ":" + version
    run("docker", "build", "--network=none", "-q", "-t", name, ".")
    return name
