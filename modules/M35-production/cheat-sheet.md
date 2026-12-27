# Final production capstone

**Establish baseline** · `3 replicas → 3 saved orders`

A replica is one running copy of a service. Here all three use the same local database.

**Identify both faults** · `health 200 → tasks 503`

A process can respond to health checks while task reads are unavailable.

**Recover and prevent** · `stable × 3 → reject candidate`

Compare every order after rollback and block the faulty build with a task-read check.

## Interview practice

What does a readiness check decide?

What proves prevention?
