# Linux file permissions simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Inspect** · `ls -l task`

No read bit means ordinary access can fail.

**Repair** · `chmod 600 task`

Only the owner gets read and write.

**Confirm** · `ls -l task`

Expect -rw------- at the start of the row.
