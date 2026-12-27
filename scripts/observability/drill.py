"""Drive a closed request window, then correlate the live monitoring backends."""
import json
import time
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from budget import assess


def get(url, **params):
    if params:
        url += "?" + urlencode(params)
    with urlopen(Request(url, headers={"Accept": "application/json"}), timeout=5) as response:
        return json.load(response)


def wait(probe, description, seconds=75):
    deadline = time.monotonic() + seconds
    last = None
    while time.monotonic() < deadline:
        try:
            value = probe()
            if value:
                return value
        except (OSError, ValueError, KeyError, IndexError) as error:
            last = error
        time.sleep(1)
    raise SystemExit(f"Timed out waiting for {description}. Last error: {last}")


def ready(url):
    with urlopen(url, timeout=3) as response:
        return response.status == 200


def query(expr):
    return get("http://prometheus:9090/api/v1/query", query=expr)["data"]["result"]


def alert(firing):
    alerts = get("http://prometheus:9090/api/v1/alerts")["data"]["alerts"]
    active = any(a["labels"]["alertname"] == "SlowTask" and a["state"] == "firing" for a in alerts)
    return active == firing and query('up{job="task-proxy"} == 1') and query("task_slow == " + str(int(firing)))


def read(delayed=False):
    req = Request("http://127.0.0.1:8000/tasks", headers={"X-Practice": "delay" if delayed else "normal"})
    with urlopen(req, timeout=7) as response:
        if not isinstance(json.load(response), list):
            raise SystemExit("Expected a task list")
        return response.headers["X-Trace-Id"]


def logs(identifier):
    expression = '{job="tasks"} |= "' + identifier + '"'
    streams = get("http://loki:3100/loki/api/v1/query_range", query=expression)["data"]["result"]
    entries = {}
    for stream in streams:
        for _, line in stream["values"]:
            row = json.loads(line)
            if row["trace_id"] == identifier and row["path"] == "/tasks":
                entries[row["service"]] = row["duration_ms"]
    if set(entries) == {"proxy", "api"}:
        return entries


def trace(identifier):
    doc = get("http://tempo:3200/api/traces/" + identifier)
    spans = {span["name"]: span for resource in doc.get("batches", doc.get("resourceSpans", []))
             for scope in resource["scopeSpans"] for span in scope["spans"]}
    for child, parent in (("api", "proxy"), ("task.lookup", "api"), ("task.encode", "api")):
        if child not in spans or parent not in spans or spans[child].get("parentSpanId") != spans[parent]["spanId"]:
            return None
    return {name: round((int(s["endTimeUnixNano"]) - int(s["startTimeUnixNano"])) / 1e6, 3)
            for name, s in spans.items() if name.startswith("task.")}


def counts():
    data = query("task_reads_total")
    values = {row["metric"]["result"]: int(float(row["value"][1])) for row in data}
    if sum(values.values()) == 100:
        return values


def incident():
    for url in ("http://api:8000/health", "http://tempo:3200/ready", "http://loki:3100/ready",
                "http://prometheus:9090/-/ready", "http://grafana:3000/api/health"):
        wait(lambda: ready(url), url)
    panel = wait(lambda: get("http://grafana:3000/api/dashboards/uid/task-incident")["dashboard"]["panels"],
                 "Grafana dashboard")
    wait(lambda: alert(False), "healthy initial scrape")
    read(True)
    identifier = read(True)
    wait(lambda: alert(True), "SlowTask firing")
    print("SlowTask firing. Trace", identifier, flush=True)
    restored = read()
    for _ in range(97):
        read()
    wait(lambda: alert(False), "alert clearance with a live scrape")
    print("SlowTask cleared. Recovery trace", restored, flush=True)
    values = wait(counts, "100 measured reads")
    entries = wait(lambda: logs(identifier), "both log sources")
    before = wait(lambda: trace(identifier), "connected slow spans")
    after = wait(lambda: trace(restored), "connected recovery spans")
    result = dict(alert=["firing", "cleared"], panels=len(panel), trace_id=identifier,
                  logs=entries, before=before, after=after, budget=assess(100, values.get("slow", 0)))
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    incident()
