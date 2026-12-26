# Practice sequence

## Guided

**Declare** · `replicas = 2`

Two local server names belong in the inventory. The exercise writes a file inside a container.

**Detect** · `tofu plan -detailed-exitcode`

After a one-server override, exit code 2 means a change is proposed. Code 1 signals an error.

**Converge** · `tofu apply`

Apply the saved repair plan. A fresh plan should exit with 0 and the inventory should contain both names.

## Independent

A temporary override reduced the inventory from two servers to one. How do you return to the declared inventory?

1. Apply the default configuration and plan again
2. Keep applying the one-server override
3. Only preview the repair

## Advanced

Edit the generated inventory after a clean plan. Which independent check detects that change?
