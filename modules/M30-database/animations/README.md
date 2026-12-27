# PostgreSQL backups and replication simulation

Step through [the offline animation](../slides.html) with the arrow keys. Predict the outcome before the final step.

**Replicate** · `pg_basebackup`

Initialize a standby from the primary. Wait for streaming and confirm a later write arrives.

**Back up** · `pg_dump -Fc`

Create a separate archive of the task database in the temporary workspace.

**Reconcile** · `pg_restore --single-transaction`

Restore on a third instance. Compare task numbers and titles in a stable order with the primary.
