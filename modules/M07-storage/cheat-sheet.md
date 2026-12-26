# When a disk looks empty

A filesystem tracks bytes and file records called inodes. Many tiny files can exhaust records long before the disk fills.

**Measure** · `df -h .`

Check available bytes on the affected filesystem.

**Compare** · `df -i .`

The sample shows no available file records.

**Recover** · `100 files → 1 archive`

After confirming the archive, removing originals releases records.

## Interview practice

What tracks file metadata?

Why might truncating a large file fail to help?

A directory entry still points at the existing file after truncation. Check both limits before choosing a repair.
