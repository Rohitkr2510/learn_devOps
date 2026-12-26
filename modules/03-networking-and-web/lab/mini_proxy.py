#!/usr/bin/env python3
"""Minimal local reverse proxy using only the Python standard library.

Forwards HTTP requests from http://127.0.0.1:<listen-port> to an upstream
backend (default http://127.0.0.1:8000), adds proxy headers, blocks /secret
with 403 Forbidden, and returns 502 Bad Gateway if the backend is down.
"""

from __future__ import annotations

import argparse
import json
import posixpath
import time
import urllib.error
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOP_BY_HOP_HEADERS = {
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailers",
    "transfer-encoding",
    "upgrade",
    "content-length",
    "server",
    "date",
}


def make_handler(upstream_base: str) -> type[BaseHTTPRequestHandler]:
    class ReverseProxyHandler(BaseHTTPRequestHandler):
        def _send_json(self, status: int, payload: dict[str, str], latency_ms: float) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.send_header("X-Forwarded-By", "learn-devops-proxy")
            self.send_header("X-Proxy-Latency-Ms", f"{latency_ms:.1f}")
            self.end_headers()
            self.wfile.write(body)

        def _forward(self) -> None:
            start = time.perf_counter()
            parsed = urllib.parse.urlsplit(self.path)
            decoded_path = urllib.parse.unquote(parsed.path or "/")
            normalized_path = posixpath.normpath(decoded_path)
            if not normalized_path.startswith("/"):
                normalized_path = f"/{normalized_path}"

            # Security rule: block private/internal path before reaching FastAPI
            if normalized_path == "/secret" or normalized_path.startswith("/secret/"):
                elapsed = (time.perf_counter() - start) * 1000
                self._send_json(403, {"detail": "Blocked by reverse proxy"}, elapsed)
                return

            target_url = f"{upstream_base.rstrip('/')}{self.path}"
            length = int(self.headers.get("Content-Length", "0") or "0")
            body = self.rfile.read(length) if length > 0 else None

            req_headers: dict[str, str] = {"X-Forwarded-For": self.client_address[0]}
            if "Content-Type" in self.headers:
                req_headers["Content-Type"] = self.headers["Content-Type"]

            req = urllib.request.Request(
                target_url,
                data=body,
                headers=req_headers,
                method=self.command,
            )

            try:
                with urllib.request.urlopen(req, timeout=5) as resp:
                    status = resp.status
                    resp_body = resp.read()
                    resp_headers = list(resp.headers.items())
            except urllib.error.HTTPError as err:
                status = err.code
                resp_body = err.read()
                resp_headers = list(err.headers.items())
            except urllib.error.URLError:
                elapsed = (time.perf_counter() - start) * 1000
                self._send_json(
                    502,
                    {"detail": "Upstream backend is unreachable (is FastAPI running?)"},
                    elapsed,
                )
                return

            elapsed = (time.perf_counter() - start) * 1000
            self.send_response(status)
            for key, value in resp_headers:
                if key.lower() not in HOP_BY_HOP_HEADERS:
                    self.send_header(key, value)
            if status not in {204, 304} and not (100 <= status < 200):
                self.send_header("Content-Length", str(len(resp_body)))
            self.send_header("X-Forwarded-By", "learn-devops-proxy")
            self.send_header("X-Proxy-Latency-Ms", f"{elapsed:.1f}")
            self.end_headers()
            if status not in {204, 304} and resp_body:
                self.wfile.write(resp_body)

        def do_GET(self) -> None:  # noqa: N802
            self._forward()

        def do_POST(self) -> None:  # noqa: N802
            self._forward()

        def do_DELETE(self) -> None:  # noqa: N802
            self._forward()

        def log_message(self, format: str, *args: object) -> None:  # noqa: A002
            print(f"[proxy] {self.address_string()} - {format % args}", flush=True)

    return ReverseProxyHandler


def main() -> int:
    parser = argparse.ArgumentParser(description="Local reverse proxy for learn_devOps Module 03")
    parser.add_argument("--listen-port", type=int, default=8080)
    parser.add_argument("--target", default="http://127.0.0.1:8000")
    args = parser.parse_args()

    parsed = urllib.parse.urlsplit(args.target)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        raise SystemExit("ERROR: --target must be an http:// or https:// URL")

    server = ThreadingHTTPServer(("127.0.0.1", args.listen_port), make_handler(args.target))
    print(f"[proxy] Listening on http://127.0.0.1:{args.listen_port} -> {args.target}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[proxy] Stopping.", flush=True)
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
