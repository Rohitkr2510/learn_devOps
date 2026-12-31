# 14 · Namespace, ServiceAccount & RBAC

## Objective

Isolate environments, give pods an identity, grant least-privilege permissions,
and test them with `kubectl auth can-i`.

## Lecture

**Namespace** = virtual cluster folder: name scoping, resource quotas,
NetworkPolicy/RBAC boundary (not a hard security boundary alone).
**ServiceAccount** = identity for pods/processes (humans use certs/OIDC).
**RBAC**: Role (permissions in one namespace) / ClusterRole (cluster-wide) +
RoleBinding/ClusterRoleBinding (who gets them). Rule = verbs (get/list/watch/
create/update/delete) × resources × apiGroups. Least privilege: start with
nothing, add exactly what app needs (often: nothing at all — set
`automountServiceAccountToken: false` if app never calls K8s API).
On EKS, **IRSA** (IAM Roles for Service Accounts) maps SA → AWS IAM role via
OIDC, so pods get AWS permissions without node-wide credentials.

```mermaid
flowchart LR
  SA[ServiceAccount km-reader] -->|RoleBinding| ROLE[Role: get,list pods]
  ROLE --> NS[(namespace km)]
```

## Demo

```bash
kubectl apply -f modules/kubernetes-mastery/manifests/14-rbac.yaml
kubectl auth can-i list pods -n km --as=system:serviceaccount:km:km-reader      # yes
kubectl auth can-i delete pods -n km --as=system:serviceaccount:km:km-reader    # no
kubectl auth can-i list secrets -n km --as=system:serviceaccount:km:km-reader   # no
kubectl -n km get role,rolebinding,sa
```

## Break it / fix it

Bind ClusterRole `cluster-admin` "to make it work" — then explain why that is
a security incident waiting to happen, and remove it. `can-i --list` shows
effective permissions; audit before granting.

## Interview questions

1. *Role vs ClusterRole?* Namespaced vs cluster-scoped permissions.
2. *How does a pod call AWS APIs safely on EKS?* IRSA: SA→IAM role via OIDC.
3. *Namespace isolation limits?* Shared kernel/nodes; combine RBAC+NetworkPolicy+quotas.

## Checklist

- [ ] Proved yes/no permissions with auth can-i
