# When a disk looks empty simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Measure** · `df -h .`

Check available bytes on the affected filesystem.

**Compare** · `df -i .`

The sample shows no available file records.

**Recover** · `100 files → 1 archive`

After confirming the archive, removing originals releases records.
