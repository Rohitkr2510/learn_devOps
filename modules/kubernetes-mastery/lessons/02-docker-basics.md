# 02 · Docker from zero

## Objective

Build an image, run a container, read logs, and explain image vs container,
layers, registry, volume and environment variables.

## Lecture

- **Image**: read-only recipe result — app + libraries + OS files, in stacked
  **layers**. Each Dockerfile instruction adds a layer; unchanged layers are
  cached, so order instructions from least- to most-changing (dependencies
  before source code).
- **Container**: a running instance of an image, with a thin writable layer.
  Delete the container and that layer is gone — data must live in a **volume**.
- **Registry**: image warehouse (Docker Hub, Amazon ECR — Elastic Container
  Registry). `docker push/pull` move images. Tag = version label; never rely
  on `latest` in production, pin versions/digests.
- **Dockerfile essentials**: `FROM` base, `WORKDIR`, `COPY`, `RUN` (build time),
  `ENV`, `EXPOSE` (documentation only), `CMD`/`ENTRYPOINT` (run time),
  non-root `USER`, multi-stage builds to keep final image small.
- A container runs **one main process** (PID 1). If it exits, container stops.
  Logs go to stdout/stderr; `docker logs` reads them. No SSH into containers
  in production — debug via logs/exec in dev only.

```mermaid
flowchart TB
  DF[Dockerfile] -->|docker build| IMG[Image: layers]
  IMG -->|docker run| C1[Container 1]
  IMG -->|docker run| C2[Container 2]
  IMG -->|docker push| REG[(Registry: Docker Hub / ECR)]
  C1 --- VOL[(Volume: survives container)]
```

## Demo

```bash
cd modules/kubernetes-mastery/manifests/docker-demo
docker build -t km-demo:1.0 .
docker run -d --name km-demo -p 8080:8000 -e APP_NAME=hello km-demo:1.0
curl http://127.0.0.1:8080/          # {"app":"hello",...}
docker ps                            # STATUS Up, PORTS 8080->8000
docker logs km-demo
docker exec km-demo id               # non-root user
docker history km-demo:1.0           # layers
docker rm -f km-demo
```

`-p 8080:8000` = publish: host port 8080 forwards to container port 8000.
Without `-p`, the app is reachable only inside Docker networks (next lesson).

## Break it / fix it

Build with a typo in `COPY` path → build fails at that layer, earlier layers
cached. Fix path, rebuild, notice cache reuse. Then run two containers from
one image on different host ports — proof image ≠ container.

## Interview questions

1. *Image vs container?* Class vs object; recipe vs dish.
2. *Why multi-stage builds?* Build tools stay in stage 1; final image small,
   smaller attack surface.
3. *Where does data survive?* Volumes / bind mounts, never writable layer.

## Checklist

- [ ] Built, ran, curled, logged, removed a container
- [ ] I can explain layers, cache, registry, volume, `-p`
