# From browser to service

The Domain Name System (DNS) maps names to addresses like a directory. A browser then connects to a numbered port where a service listens.

**Resolve** · `tasks.local → 127.0.0.1`

The sample directory points to this computer.

**Connect** · `connection refused`

The local test socket has no listener.

**Recover** · `listen → connect`

A fresh connection succeeds after the service starts.

## Interview practice

What does DNS supply here?

An unknown name fails before any connection. What should you check first?

Name resolution precedes a connection. The exercise uses a private directory so no external lookup occurs.
