# Practice sequence

## Guided

**Observe** · `up = 1`

Prometheus can reach the proxy. Check that the initial slow gauge is zero.

**Trigger** · `task_slow = 1`

Two delayed reads leave the gauge at one long enough for the alert to fire.

**Recover** · `task_slow = 0`

Fast traffic clears the alert. Verify that the target remains reachable.

## Independent

The SlowTask alert disappears. Which evidence proves recovery?

1. The chart is blank
2. The scrape still succeeds and the slow gauge returns to zero
3. The monitoring process stopped

## Advanced

Explain what the gauge shows if traffic stops immediately after a slow request.
