# 20 · EKS mapping & your honest interview story

## Objective

Map local Kind knowledge to Amazon EKS and answer "do you have Kubernetes
experience?" honestly and strongly.

## Lecture: Kind → EKS translation

| Local (this track) | EKS production |
| --- | --- |
| Kind control plane in Docker | AWS-managed control plane (HA, patched) |
| Worker container | EC2 node group / Fargate / Karpenter nodes |
| ingress-nginx | AWS Load Balancer Controller → ALB |
| local-path StorageClass | EBS CSI (gp3, RWO), EFS CSI (RWX) |
| Service LoadBalancer pending | Real NLB/ALB provisioned |
| ServiceAccount only | IRSA: SA → IAM role via OIDC |
| kubeconfig from Kind | `aws eks update-kubeconfig`, IAM auth |
| metrics-server manual | CloudWatch Container Insights + Prometheus |
| Delete cluster = cleanup | VPC, subnets, NAT, security groups, cost |

EKS specifics interviewers probe: managed node groups vs Fargate vs
self-managed; cluster/node/pod networking (VPC CNI assigns VPC IPs to pods —
IP exhaustion is a real EKS issue); IRSA vs node IAM role; aws-auth /
EKS access entries; upgrade order (control plane → addons → nodes);
private vs public API endpoint; Pod Identity (newer IRSA successor).

## Your honest story (use your own numbers, do not inflate)
>
> "At TCS my Jenkins pipelines build Docker images and deploy to EKS using
> AWS commands across 1,000+ microservices; cluster operations are owned by
> a separate AWS team, so I did not operate production clusters. To close
> that gap I built hands-on Kubernetes locally with Kind: Deployments,
> Services, Ingress, Helm, Argo CD, Prometheus/Grafana, RBAC, NetworkPolicy
> and troubleshooting CrashLoop/ImagePull/OOM issues. I understand how my
> deployments land on EKS — IRSA, ALB ingress, EBS storage — and I am ready
> to operate workloads on a managed cluster with guidance on cluster-level ops."

That answer converts a gap into evidence of initiative. Never claim
production cluster ownership you did not have.

## Demo

```bash
kubectl explain deployment.spec.strategy   # docs offline, no cluster needed
# Draw your TCS pipeline -> ECR -> EKS flow on paper; label who owns each box.
```

## Checklist

- [ ] I can map 8 Kind concepts to EKS equivalents
- [ ] I practised the honest story out loud in under 60 seconds
