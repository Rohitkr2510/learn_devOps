# M13 troubleshooting

## Verification failed

Process memory disappears when the worker exits. A durable write must be committed and the next worker must open the same store.

## Missing tools or workspace

Run `./devops setup` once to install FastAPI and the test client. Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M13` and look for three choices.
