# PostgreSQL backups and replication

PostgreSQL stores application records in a database. A replica follows changes from the primary database. A backup preserves a separate snapshot that can be restored later. These protect against different failures.

**Replicate** · `pg_basebackup`

Initialize a standby from the primary. Wait for streaming and confirm a later write arrives.

**Back up** · `pg_dump -Fc`

Create a separate archive of the task database in the temporary workspace.

**Reconcile** · `pg_restore --single-transaction`

Restore on a third instance. Compare task numbers and titles in a stable order with the primary.

## Interview questions

Which copy follows changes from the primary?

Why compare records in a fixed order?
