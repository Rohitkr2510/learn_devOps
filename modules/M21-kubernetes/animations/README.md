# Kubernetes fundamentals simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Declare** · `kubectl get deployment tasks`

One replica tells the controller to maintain one working copy.

**Interrupt** · `kubectl delete pod NAME`

Kubernetes creates another pod after the first one disappears.

**Verify** · `kubectl get pods`

Compare the new unique identifier and wait for readiness before probing the Service.
