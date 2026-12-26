# Bash backups and rotation simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Save** · `cp task backup.1`

The first run stores version one.

**Rotate** · `cp task backup.2`

Version two arrives. Remove only the stale backup.

**Restore** · `cmp restored backup.1`

Silence and exit code zero mean the bytes match.
