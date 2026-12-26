# M02 troubleshooting

## Verification failed

The local test socket has no listener. Name resolution precedes a connection. The exercise uses a private directory so no external lookup occurs.

## Missing tools or workspace

No network connection is needed for this exercise. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M02` and look for three choices.
