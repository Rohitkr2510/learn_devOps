# Practice sequence

## Guided

**Inspect** · `systemctl --user status tasks`

A failed exit tells the supervisor startup failed. This is a sample unit.

**Diagnose** · `journalctl --user -u tasks`

The message identifies the missing directory. Our local file stands in for the system journal.

**Restart** · `systemctl --user restart tasks`

After repair the practice process exits successfully with ready.

## Independent

The journal says missing task directory. What should happen before restart?

1. Create the required directory
2. Clear the journal
3. Retry unchanged

## Advanced

Preserve the first error across three restarts.
