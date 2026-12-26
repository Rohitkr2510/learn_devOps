# Bash backups and rotation

A Bash script repeats file operations in order. A retention rule limits how many copies survive. A restore test compares recovered contents with a known original.

**Save** · `cp task backup.1`

The first run stores version one.

**Rotate** · `cp task backup.2`

Version two arrives. Remove only the stale backup.

**Restore** · `cmp restored backup.1`

Silence and exit code zero mean the bytes match.

## Interview practice

What does cp produce?

Why restore an older version during a drill?

Counting backups cannot prove recovery. Check the restored content too.
