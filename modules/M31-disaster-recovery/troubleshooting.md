# M31 troubleshooting

## Missing tools

Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data.

## Unexpected evidence

If an empty service responds, check the snapshot and journal boundary. If a login fails, check whether the rebuilt application received the new credential. Never use a real database address in this exercise.

## Interrupted session

Run `./devops lab stop M31` to remove the private workspace. Expect confirmation that the session was removed. Start it again before retrying.
