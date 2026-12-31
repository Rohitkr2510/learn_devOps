# 03 · Docker networking — how containers talk to each other

## Objective

Explain bridge networks, DNS-by-container-name, published ports, and Compose
service discovery. This is the exact mental model Kubernetes Services reuse.

## Lecture

Docker creates a virtual switch (**bridge network**). Each container gets a
private IP on it (e.g. `172.18.0.2`) and its own **network namespace**
(private view of interfaces/routes). Containers on the same user-defined
bridge can reach each other by **name**: Docker runs an embedded DNS server
(`127.0.0.11`) that resolves container/service names to current IPs. IPs
change when containers restart; names do not — always connect by name.

Three traffic paths:

1. **Container → container (same network)**: use `http://api:8000` (name:port).
   No `-p` needed; the port is the container's own listening port.
2. **Host/browser → container**: needs published port `-p 8080:8000`, then
   `http://127.0.0.1:8080`. Left = host, right = container.
3. **Container → internet**: NAT (Network Address Translation) through host.
   Container → host service: `host.docker.internal` (Desktop) — avoid in prod.

Default `bridge` network has **no** name DNS; user-defined networks do.
Docker Compose creates a user-defined network per project and each **service
name** becomes a DNS name. That is why `DATABASE_URL=postgres://db:5432/app`
works in Compose — `db` is a service name, exactly like a Kubernetes Service.

```mermaid
flowchart TB
  subgraph net["Compose network (virtual switch + DNS)"]
    WEB[web container<br/>172.18.0.2] -->|http://api:8000| API[api container<br/>172.18.0.3]
    API -->|db:5432| DB[(db container<br/>172.18.0.4)]
  end
  Browser -->|127.0.0.1:8080 published| WEB
```

## Demo

```bash
cd modules/kubernetes-mastery/manifests/docker-demo
docker compose up -d --build
docker compose ps
curl http://127.0.0.1:8080/                 # web -> api -> answer
docker compose exec web getent hosts api     # name resolves to container IP
docker compose exec web curl -s http://api:8000/
docker network ls && docker network inspect docker-demo_default | head -40
docker compose down -v
```

Expected: `getent hosts api` prints an `172.x` IP; curl by name works even
though you never published api's port.

## Break it / fix it

1. `curl http://127.0.0.1:8000` on host fails (api port not published) while
   container-to-container works. Fix understanding, not config: publish only
   what the outside world needs.
2. Rename service `api`→`backend` in compose but keep `API_URL=http://api:8000`
   → DNS failure "Could not resolve host". This exact failure returns in
   Kubernetes as a wrong Service name — same debugging: check name, check DNS.

## Interview questions

1. *How do two containers communicate?* Same user-defined network, by DNS
   name + container port; embedded DNS resolves name→IP.
2. *EXPOSE vs -p?* EXPOSE documents; `-p` actually publishes to host.
3. *Why not use container IPs?* They change on restart; names are stable.

## Checklist

- [ ] I reached api by name from web, and by published port from host
- [ ] I can draw the three traffic paths from memory
