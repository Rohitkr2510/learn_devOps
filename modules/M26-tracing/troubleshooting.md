# M26 troubleshooting

## Verification failed

Compare sibling durations to isolate the artificial delay in the task lookup. Compare matching operations across requests and verify parent links. Two samples demonstrate the repair in this exercise. Use many observations for a production latency claim.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-observability` once while online to cache the monitoring services. Expect `[PASS] Observability tools ready`. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M26` and look for three choices.

## Missing or unexpected evidence

A log line can appear before the trace exporter finishes. Allow the verifier to poll Tempo. If the trace remains incomplete, compare the parent links and check that context reaches the application.
