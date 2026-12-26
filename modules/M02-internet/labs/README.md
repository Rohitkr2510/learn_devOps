# Practice sequence

## Guided

**Resolve** · `tasks.local → 127.0.0.1`

The sample directory points to this computer.

**Connect** · `connection refused`

The local test socket has no listener.

**Recover** · `listen → connect`

A fresh connection succeeds after the service starts.

## Independent

Our offline directory returns 127.0.0.1 but the connection is refused. Which layer failed?

1. Service listener
2. Name lookup
3. Page layout

## Advanced

Compare a missing directory entry with a refused connection.
