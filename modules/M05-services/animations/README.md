# Service failures and logs simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Inspect** · `systemctl --user status tasks`

A failed exit tells the supervisor startup failed. This is a sample unit.

**Diagnose** · `journalctl --user -u tasks`

The message identifies the missing directory. Our local file stands in for the system journal.

**Restart** · `systemctl --user restart tasks`

After repair the practice process exits successfully with ready.
