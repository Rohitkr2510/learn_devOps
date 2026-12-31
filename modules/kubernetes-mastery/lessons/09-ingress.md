# 09 · Ingress — HTTP routing into the cluster

## Objective

Route `http://km.local/` and `/api` to different services; explain ingress
controller vs Ingress resource, TLS termination.

## Lecture

An **Ingress** is rules (host/path → Service). It does nothing alone: an
**ingress controller** (ingress-nginx, AWS Load Balancer Controller on EKS,
Traefik…) watches Ingress objects and configures a real proxy/LB.
L7 routing: one external IP, many hosts/paths, TLS termination with certs
from Secrets (cert-manager automates Let's Encrypt). Newer **Gateway API**
is the successor with richer routing; know the name, Ingress is still common.
On Kind: install ingress-nginx Kind variant + map ports 80/443 in kind config
(already in `manifests/kind-config.yaml`), add `127.0.0.1 km.local` to hosts.

```mermaid
flowchart LR
  Browser -->|km.local/| IC[ingress-nginx controller]
  Browser -->|km.local/api| IC
  IC -->|/| WEB[Service km-web]
  IC -->|/api| API[Service km-api]
```

## Demo

```bash
kubectl apply -f https://raw.githubusercontent.com/kubernetes/ingress-nginx/main/deploy/static/provider/kind/deploy.yaml
kubectl -n ingress-nginx wait --for=condition=ready pod -l app.kubernetes.io/component=controller --timeout=180s
kubectl apply -f modules/kubernetes-mastery/manifests/09-ingress.yaml
echo "127.0.0.1 km.local" | sudo tee -a /etc/hosts   # Windows: hosts file as admin
curl http://km.local/ ; curl -H "Host: km.local" http://127.0.0.1/
kubectl describe ingress km
```

(If the raw URL is unreachable offline, the manifest still validates with
`kubectl apply --dry-run=client -f`; note it and continue — lesson 19 lists it.)

## Break it / fix it

Wrong backend service name in Ingress → 502/503 from controller, Ingress
object looks fine. Check controller logs + endpoints of backend service.
502 = controller up, backend unreachable (lesson 01 again).

## Interview questions

1. *Ingress resource vs controller?* Rules vs the proxy implementing them.
2. *NodePort vs LoadBalancer vs Ingress for production web?* Ingress/ALB:
   one LB, host/path routing, TLS.
3. *Where does TLS terminate?* Usually at ingress/LB; cert in Secret.

## Checklist

- [ ] Routed by host/path through ingress-nginx on Kind
- [ ] I can explain 502 from ingress
