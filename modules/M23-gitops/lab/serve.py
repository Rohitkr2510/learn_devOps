"""Serve only the disposable chart repository over the cluster network."""
import os
import subprocess
from http.server import BaseHTTPRequestHandler, HTTPServer


class Repository(BaseHTTPRequestHandler):
    def do_GET(self):
        self.respond("/charts.git/info/refs", "service=git-upload-pack")

    def do_POST(self):
        self.respond("/charts.git/git-upload-pack", "")

    def respond(self, path, query):
        if self.path != path + ("?" + query if query else ""):
            self.send_error(404)
            return
        size = int(self.headers.get("Content-Length", "0"))
        if not 0 <= size <= 1048576:
            self.send_error(413)
            return
        env = dict(os.environ, GIT_PROJECT_ROOT="/srv", GIT_HTTP_EXPORT_ALL="1",
                   PATH_INFO=path, QUERY_STRING=query, REQUEST_METHOD=self.command,
                   CONTENT_TYPE=self.headers.get("Content-Type", ""), CONTENT_LENGTH=str(size))
        result = subprocess.check_output(["git", "http-backend"], env=env,
                                         input=self.rfile.read(size), timeout=15)
        self.send_response(200)
        self.flush_headers()
        self.wfile.write(result)


HTTPServer(("0.0.0.0", 8080), Repository).serve_forever()
