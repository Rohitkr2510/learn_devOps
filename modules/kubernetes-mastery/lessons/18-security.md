# 18 · Security basics

## Objective

Apply least-privilege pod security, NetworkPolicy, image hygiene, and secrets hygiene.

## Lecture

Layers: **image** (minimal base, non-root USER, scan with Trivy/Checkmarx,
pin digest, sign/verify), **pod** (Pod Security Standards: privileged /
baseline / restricted; `securityContext`: runAsNonRoot, allowPrivilegeEscalation
false, drop ALL capabilities, readOnlyRootFilesystem), **network**
(NetworkPolicy default-deny + allow only needed paths; needs CNI that enforces
— Kind default kindnet does **not** enforce NetworkPolicy, Calico/Cilium do;
know this gotcha), **identity** (RBAC lesson 14, IRSA, short-lived tokens),
**secrets** (external manager, etcd encryption, never in Git/image),
**supply chain** (SBOM, admission policy Kyverno/OPA Gatekeeper).
Shared responsibility on EKS: AWS secures control plane; you secure
workloads, IAM, network, images.

## Demo

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/18-security.yaml
kubectl -n km get networkpolicy
kubectl -n km exec deploy/km-web -- id        # non-root
# scan the image if trivy installed: trivy image nginx:1.27-alpine
```

## Break it / fix it

Add `privileged: true` / run as root in a namespace labelled
`pod-security.kubernetes.io/enforce=restricted` → API server rejects pod with
clear message. Fix securityContext instead of weakening namespace.

## Interview questions

1. *How do you secure a pod?* Non-root, drop caps, RO rootfs, limits, probes.
2. *NetworkPolicy default?* Allow-all until a policy selects pod; then only allowed.
3. *Secret in Git leaked — first step?* Rotate/revoke immediately; history purge is not enough.

## Checklist

- [ ] Restricted namespace rejected a privileged pod; my app runs non-root
