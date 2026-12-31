# 08 · Service & cluster DNS — stable names for mortal pods

## Objective

Expose pods inside/outside the cluster and explain ClusterIP, NodePort,
LoadBalancer, headless services, endpoints and DNS names.

## Lecture

Pods die and IPs change, so a **Service** gives a stable virtual IP + DNS name
and load-balances across ready pods matching its **selector**. kube-proxy
programs node rules (iptables/IPVS) to forward Service IP → a pod IP.
**Endpoints/EndpointSlice** = live list of ready pod IPs behind the Service;
readiness probe failure removes a pod from endpoints without killing it.

Types: **ClusterIP** (default, inside cluster only — most services),
**NodePort** (opens port 30000–32767 on every node; local/dev),
**LoadBalancer** (cloud LB on EKS; on Kind needs cloud-provider-kind or use
port-forward/Ingress), **ExternalName** (DNS alias to outside),
**headless** (`clusterIP: None`, DNS returns pod IPs directly — StatefulSets).

DNS: `svc.namespace.svc.cluster.local`; same namespace → just `svc`.
CoreDNS runs in kube-system. This is Docker Compose service-name DNS, grown up.

```mermaid
flowchart LR
  Client -->|km-web:80 DNS| SVC[Service ClusterIP 10.96.0.10]
  SVC --> P1[pod A :8080] & P2[pod B :8080] & P3[pod C :8080]
```

## Demo

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/07-deployment.yaml
kubectl apply -f modules/kubernetes-mastery/manifests/08-service.yaml
kubectl get svc,endpointslices -l kubernetes.io/service-name=km-web
kubectl run tmp --rm -it --image=busybox:1.36 --restart=Never -- \
  sh -c 'nslookup km-web; wget -qO- http://km-web'
kubectl port-forward svc/km-web 8080:80 &  curl http://127.0.0.1:8080/; kill %1
```

## Break it / fix it

Change Service selector to `app: wrong` → endpoints empty, curl hangs/refused.
Debug order: `get svc` → `get endpoints` (empty?) → `get pods --show-labels`
(selector mismatch) → readiness. Memorise this chain; it is the #1 K8s bug.

## Interview questions

1. *Service vs Ingress?* Service = L4 stable IP/DNS + balancing; Ingress = L7 HTTP routing.
2. *How does traffic reach a pod?* DNS→ClusterIP→kube-proxy rules→ready endpoint pod.
3. *Why endpoints empty?* Selector mismatch or no ready pods.

## Checklist

- [ ] Curled a Service by DNS name from another pod
- [ ] I can debug empty endpoints in order
