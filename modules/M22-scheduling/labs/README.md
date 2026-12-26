# Practice sequence

## Guided

**Diagnose** · `kubectl describe pod NAME`

The scheduler reports that no node matches the requested label.

**Schedule** · `kubectl get nodes --show-labels`

Compare the available labels and remove the unmatched restriction from the Deployment.

**Recover** · `cat /records/task`

After a replacement uses the same volume, read back the exact text through its mount.

## Independent

The pod stays Pending because no node matches training-pool=absent. How do you run it without discarding its data claim?

1. Remove the unnecessary selector
2. Delete the storage claim
3. Restart the same pending pod

## Advanced

Compare a stopped pod with a deleted claim. Which action risks the data?
