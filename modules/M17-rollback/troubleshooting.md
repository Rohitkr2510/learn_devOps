# M17 troubleshooting

## Verification failed

A status of 503 means the task list is unavailable even though the health endpoint responds. A rollback repairs application behaviour. Data compatibility still matters. Check saved rows before declaring recovery.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` once while online to cache the application and delivery tools. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M17` and look for three choices.
