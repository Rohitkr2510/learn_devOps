# Helm and GitOps recovery

GitOps uses versioned files to describe the intended system. Helm renders a chart into Kubernetes resources. Argo Continuous Delivery (Argo CD) compares the live deployment with Git and can repair a difference automatically.

**Render** · `helm template tasks chart`

The chart asks for two ready copies behind one Service.

**Break** · `kubectl set image deployment/tasks api=learn-devops-api:missing`

The new pod cannot use the unavailable image. Healthy copies continue receiving requests.

**Reconcile** · `Synced · Healthy`

Argo CD restores the chart image and the rollout completes against the same Git revision.

## Interview practice

What turns chart templates into resource definitions?

What if the incorrect image is committed to Git?

Self-healing follows Git. A bad desired state requires a reviewed change or revert in the repository.
