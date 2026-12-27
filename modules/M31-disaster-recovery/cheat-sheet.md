# Rebuild the application after data loss

Disaster recovery means getting the service and its records back after a failure. A recovery time objective (RTO) is the target time to restore service. A recovery point objective (RPO) is how much recent history the organization can afford to lose, expressed as time.

**Record** · `2 saved + 1 journal entry`

Save a snapshot, then record a confirmed write in a separate temporary file before the simulated outage.

**Rebuild** · `new database · new login`

Remove only the labeled practice containers. Start a fresh database, reject the previous password and restore the archive.

**Recover** · `3 expected · 0 missing`

Start the application, replay the missing entry and compare all rows through the task service. Report elapsed recovery time.

## Interview questions

What does the recovery clock measure here?

Why check for a task number before replaying?
