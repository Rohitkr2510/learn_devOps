"""Deploy private copies of the persistent task service on loopback."""
import json
import os
import socket
import subprocess
import sys
import threading
import time
from contextlib import ExitStack
from http.client import HTTPConnection
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def request(port, path="/tasks", title=None):
    client = HTTPConnection("127.0.0.1", port, timeout=2)
    try:
        client.request("POST" if title else "GET", path, json.dumps({"title": title}) if title else None,
                       {"Content-Type": "application/json"})
        response = client.getresponse()
        if response.status != (201 if title else 200):
            raise OSError("Service not ready")
        return json.loads(response.read())
    finally:
        client.close()


class Replica:
    def __init__(self, stack, database, version="stable"):
        self.version = version
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            self.port = sock.getsockname()[1]
            env = dict(os.environ, TASK_DB=str(Path(database).resolve()), TASK_STORE="sqlite")
            self.proc = subprocess.Popen([sys.executable, str(Path(__file__).resolve()),
                                          str(sock.fileno()), version], env=env, pass_fds=(sock.fileno(),))
            stack.callback(self.stop)
        for _ in range(200):
            if self.proc.poll() is not None:
                break
            try:
                if request(self.port, "/health") == {"status": "ok"}:
                    return
            except OSError:
                time.sleep(.05)
        raise ValueError("Replica failed to start")

    def stop(self):
        if self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(4)
            except subprocess.TimeoutExpired:
                self.proc.kill()
                self.proc.wait()

    def ready(self):
        try:
            return self.proc.poll() is None and isinstance(request(self.port), list)
        except OSError:
            return False


def deploy(choice, check, name, task):
    with ExitStack() as stack:
        primary = Replica(stack, "primary.db")
        saved = request(primary.port, title="Keep me")
        check(choice == 2, "Give the preview its own database and process.")
        preview = Replica(stack, name + ".db")
        check(request(preview.port) == [], "Preview inherited primary records.")
        draft = request(preview.port, title=task)
        check(request(preview.port) == [draft], "Preview failed its readback.")
        print("Provisioned", name, "from the service template")
        print("Two isolated instances ready", primary.port, preview.port)
        preview.stop()
        check(not preview.ready() and request(primary.port) == [saved], "Check preview removal.")
        print("Preview removed. Primary record intact.")


def recover(choice, check):
    start = time.monotonic()

    def event(text):
        print(f"+{time.monotonic() - start:.2f}s {text}", flush=True)

    with ExitStack() as stack:
        def launch(version="stable"):
            return Replica(stack, "orders.db", version)

        fleet = [launch() for _ in range(3)]
        saved = [request(fleet[0].port, title=f"Order {n}") for n in range(3)]
        check(all(request(r.port) == saved for r in fleet), "Baseline records differ.")
        event("Three ready replicas and three acknowledged orders")
        stop = threading.Event()
        samples = []
        routes = tuple(fleet)

        def traffic():
            while not stop.is_set():
                pool = routes
                try:
                    samples.append(request(pool[len(samples) % len(pool)].port) == saved)
                except Exception:
                    samples.append(False)
                stop.wait(.04)

        thread = threading.Thread(target=traffic, daemon=True)
        thread.start()
        try:
            # Drain before rollout. Keep real reads running against the serving pool.
            routes = (fleet[0],)
            fleet[1].stop()
            fleet[2].stop()
            fleet[2] = launch("candidate")
            check(not fleet[1].ready() and not fleet[2].ready(), "Both faults must be observable.")
            event("One process down. Candidate health responds but task reads fail.")
            before = len(samples)
            check(choice == 1, "Keep serving from the ready replica while replacing both failed copies.")
            fleet[1] = launch()
            fleet[2].stop()
            fleet[2] = launch()
            check(all(r.version == "stable" and r.ready() for r in fleet), "Rollback incomplete.")
            routes = tuple(fleet)
            event("Rolled back to stable with three ready replicas")
            candidate = launch("candidate")
            if candidate.ready():
                routes = (*routes, candidate)
            check(candidate not in routes, "Readiness gate admitted the faulty candidate.")
            candidate.stop()
            event("Preventive task-read gate rejected the same release before promotion")
            check(len(samples) > before and all(request(r.port) == saved for r in fleet),
                  "Compare acknowledged orders on every replica.")
        finally:
            stop.set()
            thread.join(4)
        check(not thread.is_alive() and samples and all(samples), "Traffic lost a response or record.")
        event(f"Successful reads {len(samples)}. Failed reads 0. Missing orders 0.")


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    import uvicorn
    from app.persistent import app
    if sys.argv[2] == "candidate":
        from fastapi.responses import Response

        @app.middleware("http")
        async def regression(request, call_next):
            if request.url.path == "/tasks":
                return Response(status_code=503)
            return await call_next(request)

    uvicorn.run(app, fd=int(sys.argv[1]), log_level="error", ws="none")
