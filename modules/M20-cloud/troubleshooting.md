# M20 troubleshooting

## Verification failed

Each client asks the same local server to read the same object with its own temporary credential. Reachability and permission are separate. Compare both status and body for each identity.

## Missing tools or workspace

No network connection is needed for this exercise. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M20` and look for three choices.
