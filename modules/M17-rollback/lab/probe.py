import httpx
import sys

body = {"json": {"title": "keep this task"}} if sys.argv[1] == "POST" else {}
response = httpx.request(sys.argv[1], "http://127.0.0.1:8000/tasks", **body)
print(f"[{response.status_code},{response.text}]")
