# Recovering Git changes simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Find** · `git reflog`

Locate the detached release change after switching branches.

**Recover** · `git branch rescue HASH`

Give the recovered commit a durable name.

**Merge** · `git merge rescue`

Resolve the same-line conflict by keeping both checklist steps and commit.
