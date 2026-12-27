# Practice sequence

## Guided

**Replicate** · `pg_basebackup`

Initialize a standby from the primary. Wait for streaming and confirm a later write arrives.

**Back up** · `pg_dump -Fc`

Create a separate archive of the task database in the temporary workspace.

**Reconcile** · `pg_restore --single-transaction`

Restore on a third instance. Compare task numbers and titles in a stable order with the primary.

## Independent

Read `scripts/recovery/database.py`. Find the query that sorts rows by task number. Try the count-only choice. The lab changes a title in the disposable restored copy while leaving its count unchanged. Explain why the comparison rejects it.

## Advanced

Design an additional check for the next generated task number. Consider what would happen if the restored rows were correct but the counter restarted at one.
