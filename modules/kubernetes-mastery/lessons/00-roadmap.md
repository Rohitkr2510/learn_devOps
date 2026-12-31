# 00 · Roadmap & setup check

## Objective

Know what you will learn, in what order, and prove your laptop can run it for $0.

## Lecture (plain English)

Kubernetes (K8s — K, then 8 letters, then s) is a system that keeps containers
running the way you declared: "I want 3 copies of my app, reachable at this
address, restart them if they crash, update them without downtime." You declare
the **desired state**; Kubernetes continuously compares it with the **actual
state** and fixes differences. That loop is called **reconciliation**, and it
is the single most important idea in this whole track.

Why not just Docker? Docker runs containers on **one** machine. Kubernetes
runs them across **many** machines, replaces dead copies, balances traffic,
rolls out updates, and gives every app a stable network name. A laptop Kind
cluster pretends to be many machines using Docker containers as "nodes".

## Diagram

```mermaid
flowchart LR
  You -->|declare desired state: YAML| K8s[Kubernetes reconciliation loop]
  K8s -->|create / restart / scale| Pods[Pods on nodes]
  Pods -->|actual state| K8s
```

## Demo: check your tools

```bash
docker --version        # Docker version 27.x or newer
docker compose version  # v2.x
kubectl version --client
kind --version          # or: k3d version / minikube version
helm version --short
python3 --version
```

Missing a tool? Lesson 04 installs kubectl, Kind and Helm into `~/.local/bin`
(user-space, no sudo, $0). Docker itself: Docker Desktop (Windows/macOS) or
Docker Engine (Linux); on Windows use Ubuntu in WSL2 (Windows Subsystem for
Linux 2), not PowerShell, for every command in this track.

Expected: every command prints a version, none prints "command not found".

## Break it / fix it

Run `docker ps` with Docker Desktop stopped. You get "Cannot connect to the
Docker daemon". Fix: start Docker Desktop / `sudo systemctl start docker`.
Lesson: the Docker **client** (CLI) and **daemon** (background service) are
different things — same pattern as kubectl (client) vs API server later.

## Interview questions

1. *What problem does Kubernetes solve that Docker alone does not?*
   Multi-machine scheduling, self-healing, service discovery, rolling updates.
2. *What is desired state?* The declaration in YAML; controllers reconcile
   actual state toward it continuously.

## Checklist

- [ ] All five version commands print versions
- [ ] I can say "desired state vs actual state" in my own words
