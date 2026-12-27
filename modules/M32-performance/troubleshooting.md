# M32 troubleshooting

## Missing tools

Use Bash at the repository root on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Run `./devops setup` once online for M32. Expect `[PASS] Installed app dependencies`. Both labs then run locally.

## Unexpected evidence

Close busy programs and repeat. If the first rate already fails, there is no measured safe rate.

## Interrupted session

Run `./devops lab stop M32` to remove the private workspace. Expect confirmation that the session was removed. Start it again before retrying.
