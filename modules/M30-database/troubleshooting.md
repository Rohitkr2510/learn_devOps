# M30 troubleshooting

## Missing tools

Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data.

## Unexpected evidence

If replication times out, check Docker memory and that the primary started. If row comparison fails, compare both identifiers and titles. Only temporary copies are used. No backup of your own databases is made.

## Interrupted session

Run `./devops lab stop M30` to remove the private workspace. Expect confirmation that the session was removed. Start it again before retrying.
