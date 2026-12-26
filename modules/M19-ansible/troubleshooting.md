# M19 troubleshooting

## Verification failed

The copy task creates the missing configuration file on each host. Inspect the resulting files and require two successful recaps with zero changes on the second pass.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` once while online to cache the application and delivery tools. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M19` and look for three choices.
