# Monitoring with Prometheus and Grafana simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Observe** · `up = 1`

Prometheus can reach the proxy. Check that the initial slow gauge is zero.

**Trigger** · `task_slow = 1`

Two delayed reads leave the gauge at one long enough for the alert to fire.

**Recover** · `task_slow = 0`

Fast traffic clears the alert. Verify that the target remains reachable.
