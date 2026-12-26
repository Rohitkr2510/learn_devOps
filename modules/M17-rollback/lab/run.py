from __main__ import check, run, ROOT, LAB, PROJECT

import json
from pathlib import Path
from scripts.delivery import build, DATABASE
from __main__ import compose

stable = artifacts.get("stable") or build(ROOT, PROJECT, "stable")
print("Deploying", stable, flush=True)
fault = build(ROOT, PROJECT, "fault")
caps = dict(mem_limit="384m", cpus=1, pids_limit=128, pull_policy="never")
db = dict(image=DATABASE, **caps, environment=dict(POSTGRES_HOST_AUTH_METHOD="trust",
          POSTGRES_USER="learner", POSTGRES_DB="tasks"), volumes=["records:/var/lib/postgresql/data"],
          healthcheck=dict(test=["CMD", "pg_isready", "-U", "learner", "-d", "tasks"],
                           interval="2s", retries=20))


def deploy(image):
    api = dict(image=image, **caps, environment=dict(TASK_STORE="postgres"),
               healthcheck=dict(test=["CMD", "python", "-c",
                                      "import httpx; httpx.get('http://127.0.0.1:8000/health').raise_for_status()"],
                                interval="2s", retries=15),
               command=["python", "-m", "uvicorn", "app.persistent:app", "--host", "0.0.0.0"],
               depends_on={"db": {"condition": "service_healthy"}})
    stack = dict(services=dict(api=api, db=db), volumes={"records": {}},
                 networks={"default": {"internal": True}})
    Path("compose.json").write_text(json.dumps(stack))
    compose("up", "-d", "--wait", "--wait-timeout", "45")


def request(method):
    return json.loads(compose("exec", "-T", "api", "python", "-c",
                      (LAB / "probe.py").read_text(), method))


deploy(stable)
status, saved = request("POST")
check(status == 201, "The baseline must save a task.")
print("Before deployment", saved, flush=True)
deploy(fault)
status, _ = request("GET")
print("Faulty release", status, flush=True)
check(status == 503, "Expect a failed task read.")
check(choice != 1, "Replacing storage would discard the saved record.")
deploy(stable if choice == 3 else fault)
status, rows = request("GET")
print("After recovery", status, rows)
check(status == 200 and rows == [saved], "Roll back the application and compare the original row.")
