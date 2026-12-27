# M24 troubleshooting

## Verification failed

Two delayed reads leave the gauge at one long enough for the alert to fire. A gauge represents a current value. Compare it with the request counters and target health before claiming recovery.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-observability` once while online to cache the monitoring services. Expect `[PASS] Observability tools ready`. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M24` and look for three choices.

## Missing or unexpected evidence

If the chart is blank, check the printed local address and wait for startup. A blank chart does not prove recovery. Check the scrape and compare the current gauge with the cumulative slow counter.
