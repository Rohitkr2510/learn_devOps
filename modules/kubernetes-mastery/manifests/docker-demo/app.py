import os, json
from http.server import BaseHTTPRequestHandler, HTTPServer
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body=json.dumps({"app":os.environ.get("APP_NAME","km-demo"),"path":self.path,"ok":True}).encode()
        self.send_response(200);self.send_header("Content-Type","application/json");self.end_headers();self.wfile.write(body)
    def log_message(self,*a): pass
HTTPServer(("0.0.0.0",8000),H).serve_forever()
