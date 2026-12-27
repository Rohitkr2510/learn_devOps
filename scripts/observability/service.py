"""Instrument the sample task handler without changing earlier lessons."""
import json
import os
import time
import urllib.request

from fastapi import FastAPI, Request, Response
from opentelemetry import propagate, trace
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor
from prometheus_client import Counter, Gauge, generate_latest

from app.main import list_tasks

role = os.environ["ROLE"]
provider = TracerProvider(resource=Resource.create({"service.name": role}))
provider.add_span_processor(BatchSpanProcessor(
    OTLPSpanExporter(endpoint="http://tempo:4318/v1/traces", timeout=3), schedule_delay_millis=250))
trace.set_tracer_provider(provider)
tracer = trace.get_tracer("tasks")
app = FastAPI()
slow = Gauge("task_slow", "Last task request exceeded the 250 ms training threshold")
requests = Counter("task_reads", "Completed task reads", ["result"])


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type="text/plain")


@app.get("/tasks")
def tasks(request: Request):
    headers = {"X-Practice": request.headers.get("x-practice", "")}
    start = time.monotonic()
    with tracer.start_as_current_span(role, context=propagate.extract(dict(request.headers))) as span:
        identifier = format(span.get_span_context().trace_id, "032x")
        if role == "proxy":
            propagate.inject(headers)
            upstream = urllib.request.Request("http://api:8000/tasks", headers=headers)
            with urllib.request.urlopen(upstream, timeout=5) as result:
                body = result.read()
        else:
            with tracer.start_as_current_span("task.lookup"):
                time.sleep(0.55 if headers["X-Practice"] == "delay" else 0.01)
                rows = list_tasks()
            with tracer.start_as_current_span("task.encode"):
                body = json.dumps(rows).encode()
        duration = time.monotonic() - start
        slow.set(int(duration > 0.25))
        requests.labels("slow" if duration > 0.25 else "good").inc()
        with open(f"/events/{role}.log", "a", encoding="utf8") as log:
            print(json.dumps(dict(trace_id=identifier, service=role, path="/tasks",
                                  duration_ms=round(duration * 1000, 2))), file=log)
        return Response(body, media_type="application/json", headers={"X-Trace-Id": identifier})
