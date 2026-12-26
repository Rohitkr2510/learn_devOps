# M23 troubleshooting

## Verification failed

The new pod cannot use the unavailable image. Healthy copies continue receiving requests. Self-healing follows Git. A bad desired state requires a reviewed change or revert in the repository.

## Missing tools or workspace

Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-cluster` once while online to cache the application and cluster tools. Expect `[PASS] Cluster tools ready`. Use 64-bit Linux on x86 or Arm. Windows users can run Ubuntu in Windows Subsystem for Linux (WSL). Run `./devops doctor` to identify missing tools. If no workspace exists, run `./devops lab start M23` and look for three choices.

## Cluster startup timed out

Check that Docker can start Linux containers and has enough free disk space. Stop other practice sessions before retrying. If the first attempt was interrupted, use Stop on the same session to clean up its cluster. A new verification starts with a fresh cluster. Keep your normal Kubernetes context unchanged.
