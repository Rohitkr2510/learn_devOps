"""Offline Docker exercises. Only predefined actions run against disposable resources."""
import hashlib
from http.client import HTTPConnection
import json
from pathlib import Path
import subprocess
import tempfile
import time
import uuid

from scripts import lab_runner as runner

LAB = runner.ROOT / "modules/04-docker-and-containers/lab"
PROXY = "nginx:1.30-alpine"


def image():
    digest = hashlib.sha256()
    for path in (LAB / "Dockerfile", *(runner.ROOT / "app" / name
                  for name in ("main.py", "__init__.py", "requirements.txt"))):
        digest.update(path.read_bytes())
    return "learn-devops-api:pilot-" + digest.hexdigest()[:16]


def prepare():
    env = runner.environment()
    if not runner.available(["docker", "image", "inspect", PROXY], env):
        runner.run(["docker", "pull", PROXY], runner.ROOT, env, 180)
    if not runner.available(["docker", "image", "inspect", image()], env):
        runner.run(["docker", "build", "-f", str(LAB / "Dockerfile"), "-t", image(), "."],
                   runner.ROOT, env, 300)
    print(f"[PASS] Offline images ready: {image()} and {PROXY}")


def docker(*args, cwd=None):
    result = subprocess.run(["docker", *args], cwd=cwd, env=runner.environment(),
                            stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=65)
    if result.returncode:
        raise RuntimeError(result.stderr.strip()[-600:] or "Docker command failed")
    return result.stdout.strip()


def lifecycle(steps, name):
    events = []
    created = False
    try:
        for step, expected in zip(steps, ("created", "running", "exited", "removed")):
            if step == "create":
                docker("create", "--pull=never", "--network=none", "--name", name,
                       "--memory=512m", "--cpus=1", "--pids-limit=128", image())
                created = True
            elif not created:
                return events + [(False, "Create a container before operating on it.")]
            elif step in ("start", "stop", "rm"):
                docker(step, name)
                if step == "rm":
                    created = False
            state = docker("inspect", "-f", "{{.State.Status}}", name) if created else "removed"
            events.append((state == expected, f"docker {step} → {state} (expected {expected})"))
        return events
    finally:
        if created:
            docker("rm", "-f", name)


def request(port, path, body=None):
    client = HTTPConnection("127.0.0.1", port, timeout=3)
    try:
        client.request("POST" if body else "GET", path, json.dumps(body) if body else None,
                       {"Content-Type": "application/json"})
        res = client.getresponse()
        return res.status, res.read()
    finally:
        client.close()


def deployment(config, name, root, drill=None):
    # No browser-provided strings become commands, paths or arbitrary upstream addresses.
    endpoint = config["host"] + ":" + config["port"]
    if endpoint == "127.0.0.1:8080":
        return [(False, "That routes the proxy back to itself. Choose the backend service.")]
    nginx = (LAB / "nginx.conf").read_text().replace("server api:8000;", f"server {endpoint};")
    (root / "nginx.conf").write_text(nginx)
    caps = dict(cpus=1, mem_limit="512m", pids_limit=128, security_opt=["no-new-privileges:true"])
    services = {
        "api": dict(**caps, image=image(), read_only=True, tmpfs=["/tmp"]),
        "proxy": dict(**caps, image=PROXY, ports=["127.0.0.1::8080"],
                      volumes=["./nginx.conf:/etc/nginx/nginx.conf:ro"], depends_on=["api"]),
    }
    (root / "compose.yaml").write_text(json.dumps({"services": services}))

    def compose(*args):
        return docker("compose", "-p", name, "-f", "compose.yaml", *args, cwd=root)

    try:
        compose("up", "-d", "--no-build", "--pull", "never", "--wait", "--wait-timeout", "45")
        port = int(compose("port", "proxy", "8080").rsplit(":", 1)[1])
        status, body = request(port, "/health")
        checks = [(status == 200 and json.loads(body).get("status") == "ok",
                   f"GET /health → {status} through {endpoint}")]
        if drill and checks[0][0]:
            return drill(compose, port, nginx, root)
        if "restore" not in config:
            return checks
        checks.append((request(port, "/secret")[0] == 403, "Private route must return 403"))
        if not checks[0][0]:
            return checks + [(False, "Recovery requires a working route"), (False, "No task to verify")]
        status, body = request(port, "/tasks", {"title": "Keep this task"})
        if status != 201:
            raise RuntimeError("Could not seed a task for recovery")
        seed = json.loads(body)
        compose("stop", "proxy")
        if config["restore"] in ("both", "api"):
            compose("restart", "api")
        if config["restore"] in ("both", "proxy"):
            compose("start", "proxy")
            # Docker may assign another ephemeral port when the proxy starts again.
            port = int(compose("port", "proxy", "8080").rsplit(":", 1)[1])
        else:
            return checks + [(False, "Proxy is still stopped"), (False, "Unable to read original task")]
        for _ in range(20):
            try:
                status, body = request(port, "/tasks")
                if status == 200:
                    return checks + [(True, "Service restored"), (seed in json.loads(body), "Original task preserved")]
            except OSError:
                pass
            time.sleep(0.25)
        return checks + [(False, "Service still unavailable"), (False, "Unable to read original task")]
    finally:
        compose("down", "--timeout", "5")


def run(task, choices):
    name = "learn-pilot-" + uuid.uuid4().hex
    if task == "lifecycle":
        expected = ["create", "start", "stop", "rm"]
        if sorted(choices) != sorted(expected):
            raise ValueError("Use each lifecycle action once")
        if choices != expected:
            return [(False, "A container must exist before it starts. Stop it before removing it.")]
        return lifecycle(choices, name)
    options = {"host": ("api", "127.0.0.1"), "port": ("8000", "8080"),
               "restore": ("api", "proxy", "both")}
    fields = {"routing": ["host", "port"], "recovery": ["restore"], "exam": list(options)}[task]
    if len(fields) != len(choices) or any(v not in options[k] for k, v in zip(fields, choices)):
        raise ValueError("Choose a valid setting for every field")
    config = {"host": "api", "port": "8000", **dict(zip(fields, choices))}
    with tempfile.TemporaryDirectory(prefix="learn-pilot-") as tmp:
        return deployment(config, name, Path(tmp))
