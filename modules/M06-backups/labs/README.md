# Practice sequence

## Guided

**Save** · `cp task backup.1`

The first run stores version one.

**Rotate** · `cp task backup.2`

Version two arrives. Remove only the stale backup.

**Restore** · `cmp restored backup.1`

Silence and exit code zero mean the bytes match.

## Independent

Two scheduled runs follow an old backup. Keep the latest two and recover the first run. What should expire?

1. Newest run
2. Oldest backup
3. Both runs

## Advanced

Change the retention window to three runs and recover the middle copy.
