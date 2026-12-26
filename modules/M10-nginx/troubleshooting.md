# M10 troubleshooting

## Verification failed

Nginx selects a server from the pool for each request. A single response proves one route. Look for both backend addresses and successful results across requests.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-offline` once while online to cache the task image and Nginx. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M10` and look for three choices.
