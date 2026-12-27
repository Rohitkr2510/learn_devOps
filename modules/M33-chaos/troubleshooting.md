# M33 troubleshooting

## Missing tools

Use Bash at the repository root on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Run `./devops setup` once online for M32. Expect `[PASS] Installed app dependencies`. Both labs then run locally.

## Unexpected evidence

Allow the worker to create its marker inside the temporary directory. Retry on a local writable filesystem.

## Interrupted session

Run `./devops lab stop M33` to remove the private workspace. Expect confirmation that the session was removed. Start it again before retrying.
