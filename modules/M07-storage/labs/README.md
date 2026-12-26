# Practice sequence

## Guided

**Measure** · `df -h .`

Check available bytes on the affected filesystem.

**Compare** · `df -i .`

The sample shows no available file records.

**Recover** · `100 files → 1 archive`

After confirming the archive, removing originals releases records.

## Independent

A sample volume has 8 gigabytes available and zero free inodes. Which repair frees records?

1. Extend the same file
2. Restart the app
3. Archive many tiny files and remove verified originals

## Advanced

Design a recovery when even a new archive cannot fit locally.
