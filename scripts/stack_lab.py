from __main__ import check, run, compose, ROOT, LAB, PROJECT
import json
import os
import shutil
from pathlib import Path

image = os.environ["BASE_IMAGE"]
durable = LAB.parent.name.startswith("M15")
limits = dict(mem_limit="256m", cpus=0.5, pids_limit=96, pull_policy="never")
config = {"services": {}}
services = config["services"]
if durable:
    shutil.copy(ROOT / "app/persistent.py", ".")
    Path("Dockerfile").write_text(f"""FROM {image}
USER root
RUN mkdir /data && chown 10001:10001 /data
COPY persistent.py /app/app/
USER 10001:10001
""")
    image = PROJECT + ":tasks"
    run("docker", "build", "--network=none", "-q", "-t", image, ".")
    service = services["api"] = dict(image=image, **limits)
    if choice != 3:
        service.update(environment={"TASK_DB": "/data/tasks.db"},
                       command=["python", "-m", "uvicorn", "app.persistent:app", "--host", "0.0.0.0"])
    if choice == 2:
        config["volumes"] = {"records": {}}
        service["volumes"] = ["records:/data"]
    pool = "server api:8000;"
else:
    for name in ("api", "second"):
        services[name] = dict(image=image, **limits)
    pool = ["server 127.0.0.1:9;", "server api:8000;", "server api:8000; server second:8000;"][choice - 1]

proxy = """upstream tasks { zone tasks 64k; POOL }
server {
    listen 8080;
    location / {
        proxy_pass http://tasks;
        add_header X-Backend $upstream_addr;
    }
}
""".replace("POOL", pool)
# Compose expands dollar signs in configuration values.
config["configs"] = {"routing": {"content": proxy.replace("$", "$$")}}
services["proxy"] = dict(image="nginx:1.30-alpine", **limits,
                         configs=[dict(source="routing", target="/etc/nginx/conf.d/default.conf")],
                         depends_on={n: {"condition": "service_healthy"} for n in services},
                         healthcheck=dict(test=["CMD", "nginx", "-t"], interval="2s", retries=10))
Path("compose.json").write_text(json.dumps(config))
print(proxy, flush=True)


def up():
    compose("up", "-d", "--wait", "--wait-timeout", "45")


def probe(path, body=None):
    code = f"""import urllib.request
with urllib.request.urlopen(urllib.request.Request('http://proxy:8080/{path}', data={body!r},
        headers={{'Content-Type':'application/json'}}), timeout=4) as response:
    print(response.headers['X-Backend'])
    print(response.read().decode())
"""
    return compose("exec", "-T", "api", "python", "-c", code).splitlines()


up()
if durable:
    saved = json.loads(probe("tasks", b'{"title":"ship lesson"}')[1])
    print("Created", saved, flush=True)
    compose("down", "--timeout", "3")
    up()
    rows = json.loads(probe("tasks")[1])
    print("After recreation", rows)
    check(saved in rows, "Which storage outlives both containers?")
else:
    check(choice != 1, "The only upstream points at an unused port.")
    results = [probe("health") for _ in range(4)]
    print(results)
    check(len({host for host, _ in results}) == 2 and
          all(json.loads(body)["status"] == "ok" for _, body in results),
          "Both healthy servers must receive requests.")
