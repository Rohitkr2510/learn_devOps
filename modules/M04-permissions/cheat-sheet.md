# Linux file permissions

Linux separates the owner, group and everyone else. A permission digit adds read (4), write (2) and execute (1). Three digits describe those groups in order.

**Inspect** · `ls -l task`

No read bit means ordinary access can fail.

**Repair** · `chmod 600 task`

Only the owner gets read and write.

**Confirm** · `ls -l task`

Expect -rw------- at the start of the row.

## Interview practice

Which digit grants read alone?

Why is 644 too broad for a private export?

A successful read alone cannot prove privacy. Inspect every permission group.
