"""Exercise only a newly created task through a local lab proxy."""
import json
import sys
from http.client import HTTPConnection, HTTPException
from uuid import uuid4


def check(port: int) -> None:
    def request(method, path, status, body=None):
        client = HTTPConnection("127.0.0.1", port, timeout=5)
        try:
            client.request(method, path, body, {"Content-Type": "application/json"})
            response = client.getresponse()
            if response.status != status:
                raise ValueError(f"{method} {path} expected {status}, got {response.status}")
            if status == 204:
                if response.getheader("Content-Length") is not None:
                    raise ValueError("204 must omit Content-Length")
                return None
            return json.load(response)
        finally:
            client.close()

    def tasks():
        rows = request("GET", "/tasks", 200)
        if not isinstance(rows, list) or not all(isinstance(r, dict) and type(r.get("id")) is int for r in rows):
            raise ValueError("Expected a task list with numeric identifiers")
        return {r["id"]: r for r in rows}

    before = tasks()
    title = f"Verification {uuid4().hex}"
    created = request("POST", "/tasks", 201, json.dumps({"title": title}))
    task_id = created.get("id") if isinstance(created, dict) else None
    if type(task_id) is not int or task_id < 1 or task_id in before:
        raise ValueError("Expected a new positive task identifier")
    expected = {"id": task_id, "title": title, "done": False}
    if created != expected or tasks().get(task_id) != expected:
        raise ValueError("Task read-back failed, skipping deletion")
    print(f"[PASS] Created and read task {task_id} (201, 200)")
    request("DELETE", f"/tasks/{task_id}", 204)
    after = tasks()
    if task_id in after or any(after.get(k) != v for k, v in before.items()):
        raise ValueError("Deletion failed or an existing task changed")
    print(f"[PASS] Deleted only task {task_id} (204, no Content-Length) and confirmed removal")


if __name__ == "__main__":
    try:
        check(int(sys.argv[1]))
    except (HTTPException, OSError, ValueError, OverflowError) as exc:
        sys.exit(f"[FAIL] Task verification failed. Check proxy and app logs. {exc}")
