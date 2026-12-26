# Scheduling and persistent storage simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Diagnose** · `kubectl describe pod NAME`

The scheduler reports that no node matches the requested label.

**Schedule** · `kubectl get nodes --show-labels`

Compare the available labels and remove the unmatched restriction from the Deployment.

**Recover** · `cat /records/task`

After a replacement uses the same volume, read back the exact text through its mount.
