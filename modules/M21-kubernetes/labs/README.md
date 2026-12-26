# Practice sequence

## Guided

**Declare** · `kubectl get deployment tasks`

One replica tells the controller to maintain one working copy.

**Interrupt** · `kubectl delete pod NAME`

Kubernetes creates another pod after the first one disappears.

**Verify** · `kubectl get pods`

Compare the new unique identifier and wait for readiness before probing the Service.

## Independent

One replica should be running. Which action demonstrates automatic replacement while keeping the desired count at one?

1. Delete the Deployment
2. Delete just the managed pod
3. Scale the Deployment to zero

## Advanced

Scale to two replicas and record whether a probe succeeds during replacement.
