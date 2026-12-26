from fastapi.testclient import TestClient
from app.persistent import app
import os

os.environ["TASK_DB"] = "/tmp/check.db"
with TestClient(app) as client:
    result = client.post("/tasks", json={"title": "release"})
    print("Creation status", result.status_code)
    if result.status_code != 201:
        raise SystemExit(42)
    if result.json()["title"] != "release" or client.get("/tasks").json() != [result.json()]:
        raise SystemExit(43)
