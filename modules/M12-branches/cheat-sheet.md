# Recovering Git changes

A Git branch points to a line of work. The local reference log (reflog) records where a pointer has been. A conflict asks you to reconcile overlapping edits.

**Find** · `git reflog`

Locate the detached release change after switching branches.

**Recover** · `git branch rescue HASH`

Give the recovered commit a durable name.

**Merge** · `git merge rescue`

Resolve the same-line conflict by keeping both checklist steps and commit.

## Interview practice

What finds recent local pointer changes?

Why create a branch promptly after recovery?

A named branch keeps the commit reachable. Inspect the final file even when Git reports a successful merge.
