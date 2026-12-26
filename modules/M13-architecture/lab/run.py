from __main__ import check, run, ROOT, LAB, PROJECT

import json
import os

worker = """from fastapi.testclient import TestClient
import sys
from app.MODULE import app
with TestClient(app) as client:
    if sys.argv[1] == "write":
        response = client.post("/tasks", json={"title":"ship lesson"})
        response.raise_for_status()
    else:
        response = client.get("/tasks")
    print(response.text)
""".replace("MODULE", "main" if choice == 2 else "persistent")


def request(action):
    path = action if choice == 1 else "shared"
    env = dict(os.environ, TASK_DB=os.path.abspath(path))
    return json.loads(run("python3", "-c", worker, action, cwd=ROOT, env=env))


saved = request("write")
rows = request("read")
print("Created", saved, "After worker restart", rows)
check(saved in rows, "Use the same durable store in both workers.")
