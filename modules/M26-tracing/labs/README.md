# Practice sequence

## Guided

**Follow** · `proxy → api`

The proxy span is the parent of the application span. Their durations overlap.

**Compare** · `task.lookup vs task.encode`

Compare sibling durations to isolate the artificial delay in the task lookup.

**Retest** · `before − after`

Compare the same operation on a second request after removing the delay. Report the saving in milliseconds.

## Independent

The task read is slow. Which operation should you investigate first among the measured child operations?

1. task.lookup
2. task.encode
3. The Grafana dashboard refresh

## Advanced

Estimate the percentage reduction in lookup time from your measured spans.
