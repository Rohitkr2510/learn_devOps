# Service failures and logs

A service runs work for other programs. On Linux, systemd can supervise it and keep a journal of messages. This lab models a startup check with a child process and a private log.

**Inspect** · `systemctl --user status tasks`

A failed exit tells the supervisor startup failed. This is a sample unit.

**Diagnose** · `journalctl --user -u tasks`

The message identifies the missing directory. Our local file stands in for the system journal.

**Restart** · `systemctl --user restart tasks`

After repair the practice process exits successfully with ready.

## Interview practice

Where is the cause most likely recorded?

Why capture the first error before restarting?

A service manager can retry a process. The underlying dependency must also be available.
