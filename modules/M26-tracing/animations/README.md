# Distributed tracing with OpenTelemetry and Tempo simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Follow** · `proxy → api`

The proxy span is the parent of the application span. Their durations overlap.

**Compare** · `task.lookup vs task.encode`

Compare sibling durations to isolate the artificial delay in the task lookup.

**Retest** · `before − after`

Compare the same operation on a second request after removing the delay. Report the saving in milliseconds.
