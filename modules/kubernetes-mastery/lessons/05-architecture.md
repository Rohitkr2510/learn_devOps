# 05 · Kubernetes architecture

## Objective

Name every control-plane and node component, what it does, and trace
"kubectl apply" end to end.

## Lecture

**Control plane** (the brain, managed for you on EKS):

- **API server**: front door; every read/write goes through it (auth, validation).
- **etcd**: strongly-consistent key-value store; the cluster's only database.
  Back up etcd = back up cluster state.
- **Scheduler**: picks a node for each unscheduled pod (resources, affinity, taints).
- **Controller manager**: runs reconciliation loops (Deployment, ReplicaSet,
  Node, Job controllers…): watch desired vs actual, act to close the gap.
- **Cloud controller manager**: talks to cloud (load balancers, volumes) on EKS/GKE.

**Node** (worker machine):

- **kubelet**: agent that starts/stops pods via container runtime, reports status, runs probes.
- **kube-proxy**: programs networking rules so Service IPs route to pods.
- **Container runtime**: containerd/CRI-O actually runs containers (Docker
  Engine is no longer the runtime; images are still OCI-standard).

Flow: `kubectl apply` → API server validates + stores in etcd → Deployment
controller creates ReplicaSet → ReplicaSet creates Pods (unscheduled) →
Scheduler assigns node → kubelet on that node pulls image, starts containers →
readiness probe passes → endpoints updated → Service traffic flows.

```mermaid
flowchart LR
  kubectl --> API[API server] --> etcd[(etcd)]
  API --> CM[Controllers] --> RS[ReplicaSet] --> Pod[Pods unscheduled]
  Sched[Scheduler] -->|assign node| Pod
  Pod --> Kubelet[kubelet + containerd] --> Running[Running containers]
```

## Demo

```bash
kubectl get pods -n kube-system     # etcd, apiserver, scheduler, controllers (Kind: static pods)
kubectl get componentstatuses 2>/dev/null || kubectl get --raw='/readyz?verbose' | head
kubectl describe node km-worker | head -40   # capacity, allocatable, conditions
kubectl api-resources | head -30             # every kind the API knows
```

## Break it / fix it

Delete a kube-system pod (e.g. kube-proxy) — it comes back: DaemonSet/static
pod reconciliation. This is self-healing you will rely on for your own apps.

## Interview questions

1. *What happens when you kubectl apply a Deployment?* (Trace flow above.)
2. *What if etcd is lost?* Cluster state lost; running pods keep running
   briefly but nothing can change — hence backups/snapshots.
3. *Scheduler vs kubelet?* Scheduler decides *where*; kubelet *runs* it there.
4. *Is Docker required on nodes?* No — containerd via CRI; Docker images work.

## Checklist

- [ ] I can trace apply→running pod without notes
- [ ] I know which parts EKS manages for me
