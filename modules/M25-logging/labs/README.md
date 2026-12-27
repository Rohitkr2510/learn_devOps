# Practice sequence

## Guided

**Collect** · `job = tasks`

Alloy tails the two practice files. A job label narrows the search to the task system.

**Filter** · `trace_id`

Use the slow request identifier to filter the body of each line.

**Compare** · `proxy → api`

Both events should carry the same identifier and route. Their durations overlap.

## Independent

Many task requests reach the same route in one second. What links exactly one proxy event to one application event?

1. The route alone
2. The nearest timestamp
3. The shared trace identifier

## Advanced

Compare the two durations. What could account for the difference?
