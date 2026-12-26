# Reproducible infrastructure with OpenTofu simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Declare** · `replicas = 2`

Two local server names belong in the inventory. The exercise writes a file inside a container.

**Detect** · `tofu plan -detailed-exitcode`

After a one-server override, exit code 2 means a change is proposed. Code 1 signals an error.

**Converge** · `tofu apply`

Apply the saved repair plan. A fresh plan should exit with 0 and the inventory should contain both names.
