# Centralized logging with Loki and Alloy

A log is a record of an event. The proxy forwards a task read to the application. Each writes a structured line. Grafana Alloy collects the files and ships them to Loki so you can search one place.

**Collect** · `job = tasks`

Alloy tails the two practice files. A job label narrows the search to the task system.

**Filter** · `trace_id`

Use the slow request identifier to filter the body of each line.

**Compare** · `proxy → api`

Both events should carry the same identifier and route. Their durations overlap.

## Interview practice

Which component forwards log lines?

Why keep a unique identifier in the line instead of a stream label?

Use labels with a small stable set of values to select streams. Then filter their content for a single request.
