# M25 troubleshooting

## Verification failed

Use the slow request identifier to filter the body of each line. Use labels with a small stable set of values to select streams. Then filter their content for a single request.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-observability` once while online to cache the monitoring services. Expect `[PASS] Observability tools ready`. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M25` and look for three choices.

## Missing or unexpected evidence

If you find only one service, inspect the collector file matcher and both file names. Use the slow trace identifier from the current run. A different run creates fresh identifiers.
