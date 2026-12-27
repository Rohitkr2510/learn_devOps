# M28 troubleshooting

## Missing tools

Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data.

## Unexpected evidence

If the first scan finds nothing, check the training rule and input archive. If the inventory lacks the database driver, repeat preparation to refresh the application image.

## Interrupted session

Run `./devops lab stop M28` to remove the private workspace. Expect confirmation that the session was removed. Start it again before retrying.
