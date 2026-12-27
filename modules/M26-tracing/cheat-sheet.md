# Distributed tracing with OpenTelemetry and Tempo

A trace follows a request across services. A span records one timed operation. OpenTelemetry passes the trace context along the request path and exports spans. Tempo stores them for inspection.

**Follow** · `proxy → api`

The proxy span is the parent of the application span. Their durations overlap.

**Compare** · `task.lookup vs task.encode`

Compare sibling durations to isolate the artificial delay in the task lookup.

**Retest** · `before − after`

Compare the same operation on a second request after removing the delay. Report the saving in milliseconds.

## Interview practice

What represents one timed operation?

Why avoid summing every span in a trace?

Compare matching operations across requests and verify parent links. Two samples demonstrate the repair in this exercise. Use many observations for a production latency claim.
