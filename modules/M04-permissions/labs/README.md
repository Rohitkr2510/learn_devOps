# Practice sequence

## Guided

**Inspect** · `ls -l task`

No read bit means ordinary access can fail.

**Repair** · `chmod 600 task`

Only the owner gets read and write.

**Confirm** · `ls -l task`

Expect -rw------- at the start of the row.

## Independent

The owner needs read and write access to a private task file. Which mode grants exactly that?

1. 644
2. 400
3. 600

## Advanced

Compare modes 600 and 640 for a shared group.
