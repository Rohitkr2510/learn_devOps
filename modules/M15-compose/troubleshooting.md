# M15 troubleshooting

## Verification failed

The ordinary shutdown preserves named volumes. Recreate both services. Removing volumes removes stored rows. Keep destructive cleanup separate from a restart drill.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-offline` once while online to cache the task image and Nginx. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M15` and look for three choices.
