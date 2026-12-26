# Scheduling and persistent storage

A scheduler matches a pod to a machine called a node. Labels describe each node. A selector restricts where a pod may run. A persistent volume claim asks for storage with a lifetime separate from a single pod.

**Diagnose** · `kubectl describe pod NAME`

The scheduler reports that no node matches the requested label.

**Schedule** · `kubectl get nodes --show-labels`

Compare the available labels and remove the unmatched restriction from the Deployment.

**Recover** · `cat /records/task`

After a replacement uses the same volume, read back the exact text through its mount.

## Interview practice

What decides which node receives a pod?

Does this single-node exercise prove recovery after losing the node?

A volume can survive a pod restart on one node. Cross-node recovery requires a suitable storage backend and a separate test.
