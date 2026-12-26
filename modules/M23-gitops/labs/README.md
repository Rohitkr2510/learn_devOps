# Practice sequence

## Guided

**Render** · `helm template tasks chart`

The chart asks for two ready copies behind one Service.

**Break** · `kubectl set image deployment/tasks api=learn-devops-api:missing`

The new pod cannot use the unavailable image. Healthy copies continue receiving requests.

**Reconcile** · `Synced · Healthy`

Argo CD restores the chart image and the rollout completes against the same Git revision.

## Independent

Someone sets an unavailable image on the live Deployment. Git still has a working version. Which action proves automatic drift recovery?

1. Commit the missing image to Git
2. Disable the controller
3. Keep Git unchanged and observe self-healing

## Advanced

Explain how to recover a broken Git revision without fighting the reconciliation loop.
