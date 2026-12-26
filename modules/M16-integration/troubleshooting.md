# M16 troubleshooting

## Verification failed

The client expects 201 for a newly created record. A healthy process can still break that promise. Check the status and read the task back. Compare image identifiers after promotion to prove which bytes were tested.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` once while online to cache the application and delivery tools. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M16` and look for three choices.
