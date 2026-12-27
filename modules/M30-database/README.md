# M30 · PostgreSQL backups and replication

PostgreSQL stores application records in a database. A replica follows changes from the primary database. A backup preserves a separate snapshot that can be restored later. These protect against different failures.

A replica resembles a second screen showing the same document. If someone deletes a line, the deletion also reaches that screen. A saved copy made before the deletion gives you another recovery option.

## Before you begin

Continue from M29. Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data.

## Predict the outcome

Three records appear on the standby. What would prove the backup is usable?

1. Trust the replica without restoring
2. Compare only the number of rows
3. Restore into a fresh database and compare every ordered record

Watch the [animated steps](slides.html). The commands in the illustrations describe the temporary lab. Use the launcher for the actual experiment.

## Read the evidence

The exercise creates a primary database, a read-only standby and a separate restore destination on a private network. A restricted replication login initializes the standby. A third task is inserted after streaming starts. Seeing that task on the standby proves that it followed a later change.

**Replicate** · `pg_basebackup`

Initialize a standby from the primary. Wait for streaming and confirm a later write arrives.

**Back up** · `pg_dump -Fc`

Create a separate archive of the task database in the temporary workspace.

**Reconcile** · `pg_restore --single-transaction`

Restore on a third instance. Compare task numbers and titles in a stable order with the primary.

## Run the exercise

In the learning dashboard choose **Security and recovery**, open this module and start the lab. Select one response and verify. The terminal path uses a separate session.

```bash
./devops lab start M30
```

Expect three choices and a session path. Replace N with your chosen number.

```bash
./devops lab verify M30 --choice N
```

Read the evidence before the final `[PASS] Verified M30` or retry hint. Each attempt uses disposable resources. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M30
```

Expect the session to be removed. Docker keeps the prepared images.

## Independent investigation

Read `scripts/recovery/database.py`. Find the query that sorts rows by task number. Try the count-only choice. The lab changes a title in the disposable restored copy while leaving its count unchanged. Explain why the comparison rejects it.

## Take it further

Design an additional check for the next generated task number. Consider what would happen if the restored rows were correct but the counter restarted at one.
