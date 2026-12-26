from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import secrets
import threading

from __main__ import check

# A throwaway identity service issues opaque credentials for this run only.
tokens = {secrets.token_hex(24): user for user in ("reader", "guest")}
allowed = [{"reader", "guest"}, set(), {"reader"}][choice - 1]
record = Path("task.json")
record.write_bytes(b'{"title":"release rehearsal"}')


class Bucket(BaseHTTPRequestHandler):
    def do_GET(self):
        principal = tokens.get(self.headers.get("Authorization", ""))
        if principal not in allowed or self.path != "/tasks/task.json":
            self.send_response(403)
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(record.read_bytes())


with HTTPServer(("127.0.0.1", 0), Bucket) as server:
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        observed = {}
        for token, name in tokens.items():
            connection = HTTPConnection(*server.server_address, timeout=3)
            connection.request("GET", "/tasks/task.json", headers={"Authorization": token})
            reply = connection.getresponse()
            observed[name] = reply.status, reply.read()
            print(name, reply.status)
            connection.close()
        check(observed == {"reader": (200, record.read_bytes()), "guest": (403, b"")},
              "Require the exact object for the reader and an empty denial for the guest.")
    finally:
        server.shutdown()
        thread.join()
