# Site reliability and incident response

Site reliability engineering (SRE) measures how well a service works for users. A service level indicator (SLI) is the measured good fraction. A service level objective (SLO) is the target. An error budget counts how many bad outcomes the target allows.

**Measure** · `98 / 100`

Count every completed practice read. Exactly two include the injected delay in a normal run.

**Budget** · `1 allowed − 2 slow`

The allowance is one slow request. A negative balance records how far the service exceeded it.

**Respond** · `Hold optional changes`

Record user impact, mitigate the delay, confirm recovery and assign a follow-up owner.

## Interview practice

What measures actual user outcomes?

Why can the alert clear while the budget stays exhausted?

Recovery changes the latest observation. It cannot rewrite the completed window. The exercise policy permits urgent repairs while optional releases wait.
