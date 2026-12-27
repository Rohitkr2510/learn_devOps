"""A bounded, loopback-only open-loop load test."""
import asyncio
import socket
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from http.client import HTTPConnection

import uvicorn
from __main__ import ROOT, check

sys.path.insert(0, str(ROOT))
from app.main import app

lane = asyncio.Lock()


@app.middleware("http")
async def limit_capacity(request, call_next):
    async with lane:
        await asyncio.sleep(0.04)
        return await call_next(request)


def read_task_list(arrival):
    time.sleep(max(0, arrival - time.monotonic()))
    client = HTTPConnection("127.0.0.1", port, timeout=4)
    try:
        client.request("GET", "/tasks")
        response = client.getresponse()
        check(response.status == 200 and response.read() == b"[]", "Check task service health.")
        return (time.monotonic() - arrival) * 1000
    finally:
        client.close()


with socket.socket() as sock:
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    server = uvicorn.Server(uvicorn.Config(app, log_level="error", ws="none"))
    thread = threading.Thread(target=server.run, kwargs={"sockets": [sock]}, daemon=True)
    thread.start()
    try:
        for _ in range(200):
            if server.started:
                break
            time.sleep(0.01)
        check(server.started, "Local server could not start.")
        read_task_list(time.monotonic())
        ceiling = 0
        breach = None
        # Four clients bound thread stacks under the lab memory cap.
        # Scheduled arrivals include time waiting for a client.
        with ThreadPoolExecutor(max_workers=4) as pool:
            for rate in (10, 20, 40):
                start = time.monotonic() + 0.03
                samples = sorted(pool.map(read_task_list, [start + n / rate for n in range(20)]))
                p95 = samples[18]
                print(f"{rate} requests/second | p95 {p95:.1f} ms | target 150 ms")
                if breach is None:
                    if p95 > 150:
                        breach = rate
                    else:
                        ceiling = rate
        print("First breach", breach, "| planning rate with reserve", int(ceiling * .8))
        check(ceiling and breach, "Repeat on an idle machine to bracket the target.")
        check(choice == 2, "Use the last passing step before a breach.")
    finally:
        server.should_exit = True
        thread.join(5)
        check(not thread.is_alive(), "Server did not stop.")
