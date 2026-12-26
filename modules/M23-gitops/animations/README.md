# Helm and GitOps recovery simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Render** · `helm template tasks chart`

The chart asks for two ready copies behind one Service.

**Break** · `kubectl set image deployment/tasks api=learn-devops-api:missing`

The new pod cannot use the unavailable image. Healthy copies continue receiving requests.

**Reconcile** · `Synced · Healthy`

Argo CD restores the chart image and the rollout completes against the same Git revision.
