"""INC-001 against the local Docker pilot with an isolated Compose project."""
import json
import tempfile
import time
import uuid
from pathlib import Path

from scripts import pilot
from . import DrillInterrupt


def exercise(interrupt=False):
    name = "learn-incident-" + uuid.uuid4().hex

    def drill(compose, port, nginx, root):
        status, body = pilot.request(port, "/tasks", {"title": "Preserve this order"})
        if status != 201:
            raise ValueError("Task creation failed")
        expected = [json.loads(body)]

        def deploy(config):
            (root / "nginx.conf").write_text(config)
            compose("up", "-d", "--no-deps", "--force-recreate", "--pull", "never", "proxy")
            address = int(compose("port", "proxy", "8080").rsplit(":", 1)[1])
            for _ in range(30):
                try:
                    return [pilot.request(address, "/tasks") for _ in range(3)]
                except OSError:
                    time.sleep(.2)
            raise ValueError("Proxy failed to start")

        failed = deploy(nginx.replace("server api:8000;", "server api:8001;"))
        print("Fault responses", [s for s, _ in failed])
        if any(s != 502 for s, _ in failed):
            raise ValueError("Expected three gateway failures")
        print(compose("logs", "--tail", "4", "proxy"))
        if interrupt:
            raise DrillInterrupt()
        if any(s != 200 or json.loads(b) != expected for s, b in deploy(nginx)):
            raise ValueError("Original task missing or changed")
        print("Recovered 200 and preserved task")
        return True

    try:
        with tempfile.TemporaryDirectory() as folder:
            if pilot.deployment({"host": "api", "port": "8000"}, name, Path(folder), drill) is not True:
                raise ValueError("Baseline unavailable")
    except DrillInterrupt:
        print("Interrupted after injection")
    except RuntimeError as error:
        raise ValueError(str(error)) from error
    finally:
        for kind in ("container", "network", "volume"):
            flags = ["-a"] if kind == "container" else []
            if pilot.docker(kind, "ls", "-q", *flags, "--filter", "label=com.docker.compose.project=" + name):
                raise ValueError("Check remaining resources for " + name)
    print("[PASS] INC-001 cleanup verified")
