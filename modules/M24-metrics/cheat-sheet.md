# Monitoring with Prometheus and Grafana

A metric is a number sampled over time. Prometheus collects measurements from the task proxy. Grafana displays them. The training alert fires when the latest task read stays above 250 milliseconds for two seconds of evaluation.

**Observe** · `up = 1`

Prometheus can reach the proxy. Check that the initial slow gauge is zero.

**Trigger** · `task_slow = 1`

Two delayed reads leave the gauge at one long enough for the alert to fire.

**Recover** · `task_slow = 0`

Fast traffic clears the alert. Verify that the target remains reachable.

## Interview practice

Which tool evaluates the alert rule?

Why can the last-read gauge mislead you during quiet periods?

A gauge represents a current value. Compare it with the request counters and target health before claiming recovery.
