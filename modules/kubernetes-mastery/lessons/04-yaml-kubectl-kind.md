# 04 · YAML, kubectl & your $0 local cluster (Kind)

## Objective

Read/write YAML manifests, install tools user-space, create a Kind cluster,
and use kubectl confidently.

## Lecture

**YAML** is indentation-based data. Rules that bite beginners: spaces only
(never tabs), 2-space indent, `key: value`, lists start with `-`, strings
with `:` or starting with `*`/`{` need quotes. Every Kubernetes manifest has
four top fields: `apiVersion` (which API group/version), `kind` (object type),
`metadata` (name, namespace, labels), `spec` (desired state).

**kubectl** is the CLI client; it talks HTTPS to the cluster **API server**
using a **kubeconfig** file (`~/.kube/config`) holding cluster address +
credentials + current context. **Kind** (Kubernetes in Docker) runs each node
as a Docker container — real Kubernetes, $0, deletable in seconds.
Alternatives: k3d (k3s in Docker, lighter), minikube (VM/driver based).
Kind is this track's default because EKS-like behaviour, fast, CI-friendly.

## Demo: install (Linux/WSL2, user-space, no sudo)

```bash
mkdir -p ~/.local/bin
curl -Lo ~/.local/bin/kubectl https://dl.k8s.io/release/v1.31.0/bin/linux/amd64/kubectl
curl -Lo ~/.local/bin/kind https://kind.sigs.k8s.io/dl/v0.24.0/kind-linux-amd64
curl -fsSL https://get.helm.sh/helm-v3.16.2-linux-amd64.tar.gz | tar -xz -C /tmp
cp /tmp/linux-amd64/helm ~/.local/bin/
chmod +x ~/.local/bin/{kubectl,kind,helm}
export PATH="$HOME/.local/bin:$PATH"   # add to ~/.bashrc to keep
```

macOS: `brew install kubectl kind helm`. Windows: run all of this in WSL2 Ubuntu.

```bash
kind create cluster --name km --config modules/kubernetes-mastery/manifests/kind-config.yaml
kubectl cluster-info
kubectl get nodes -o wide        # km-control-plane, km-worker  Ready
kubectl get pods -A              # system pods in kube-system
kubectl config current-context   # kind-km
```

Expected: 2 nodes `Ready`. First creation downloads node image (~1 GB once).

Daily kubectl: `get`, `describe` (events at bottom!), `logs`, `exec -it`,
`apply -f`, `delete -f`, `port-forward`, `-n <namespace>`, `-o yaml`,
`--dry-run=client -o yaml` (validate without cluster), `explain pod.spec`.

## Break it / fix it

Indent a manifest with a tab → YAML parse error naming the line. Fix spaces.
`kubectl get pods` with Docker stopped → connection refused to API server;
start Docker, cluster containers resume. Delete cluster:
`kind delete cluster --name km` — everything inside is gone, by design.

## Interview questions

1. *What is kubeconfig/context?* Client config: cluster + user + namespace;
   context selects which combination kubectl uses.
2. *Kind vs minikube vs EKS?* Kind/k3d/minikube = local learning; EKS =
   managed production control plane on AWS.
3. *apply vs create?* apply is declarative/idempotent (re-runnable), create
   is imperative and fails if object exists.

## Checklist

- [ ] Cluster up, 2 nodes Ready, I know how to delete it
- [ ] I can name apiVersion/kind/metadata/spec in any manifest
