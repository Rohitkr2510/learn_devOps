# Kubernetes fundamentals

Kubernetes runs containers in units called pods. A Deployment declares how many copies should be ready. Its controller works to restore that count. A Service gives clients one address for the ready pods.

**Declare** · `kubectl get deployment tasks`

One replica tells the controller to maintain one working copy.

**Interrupt** · `kubectl delete pod NAME`

Kubernetes creates another pod after the first one disappears.

**Verify** · `kubectl get pods`

Compare the new unique identifier and wait for readiness before probing the Service.

## Interview practice

What groups the running application containers?

Why check the Service after replacement?

A different pod identifier proves replacement. A successful request verifies that the Service can reach the new application.
