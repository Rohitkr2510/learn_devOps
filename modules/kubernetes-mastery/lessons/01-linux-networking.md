# 01 · Linux & networking prerequisites

## Objective

Understand process, port, IP address, DNS and HTTP well enough that Kubernetes
networking later feels obvious.

## Lecture

- **Process**: a running program. Containers are just isolated processes.
- **Port**: a numbered door on a machine (0–65535). One process listens on one
  port, e.g. a web app on 8000, Postgres on 5432, Nginx on 80.
- **IP address**: the machine's address, e.g. `127.0.0.1` = "this machine"
  (localhost). `0.0.0.0` as a *bind* address means "listen on all interfaces".
  Classic bug: app binds `127.0.0.1` inside a container, so nobody outside the
  container can reach it. Bind `0.0.0.0` in containers.
- **DNS (Domain Name System)**: phonebook turning names into IPs. In Docker
  and Kubernetes, service *names* resolve automatically — you almost never
  hard-code IPs.
- **HTTP**: request/response text protocol. `curl -v http://localhost:8000/health`
  shows status code (200 ok, 404 not found, 502 bad gateway = proxy up,
  backend down).
- **TCP vs UDP**: TCP = reliable, ordered (web, databases). UDP = fast,
  fire-and-forget (DNS queries, video).
- **CIDR** like `10.0.0.0/16`: a range of IPs; `/16` = first 16 bits fixed.
  Kubernetes pod/service networks are CIDR ranges — just recognise the shape.

```mermaid
flowchart LR
  Browser -->|DNS: name to IP| DNS
  Browser -->|TCP to IP:port, HTTP GET /| App[Process listening on port 8000]
  App -->|200 OK + body| Browser
```

## Demo (no Docker needed)

```bash
python3 -m http.server 8000 &      # serve current folder
curl -s -o /dev/null -w "%{http_code}\n" http://127.0.0.1:8000/   # 200
ss -tlnp | grep 8000               # who listens on 8000 (Linux; macOS: lsof -i :8000)
ps aux | grep http.server
kill %1
ping -c1 127.0.0.1
nslookup localhost                 # name -> 127.0.0.1
```

## Break it / fix it

`curl http://127.0.0.1:9999` → "Connection refused" = nothing listens there.
That is different from a **timeout** (packets dropped / firewall / wrong IP)
and from **502** (proxy reached, backend dead). Naming the failure class is
half of troubleshooting — remember these three.

## Interview questions

1. *Connection refused vs timeout?* Refused = host reachable, port closed.
   Timeout = no reply at all (firewall, routing, host down).
2. *Why bind 0.0.0.0 in a container?* So traffic forwarded into the container
   network namespace is accepted, not only loopback.

## Checklist

- [ ] I served a page with python and curled it
- [ ] I can explain port, DNS, 200/404/502, refused vs timeout
