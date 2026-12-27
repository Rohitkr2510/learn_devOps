# Practice sequence

## Guided

**Measure** · `98 / 100`

Count every completed practice read. Exactly two include the injected delay in a normal run.

**Budget** · `1 allowed − 2 slow`

The allowance is one slow request. A negative balance records how far the service exceeded it.

**Respond** · `Hold optional changes`

Record user impact, mitigate the delay, confirm recovery and assign a follow-up owner.

## Independent

The target is 99 percent within 250 milliseconds. Two of 100 reads were slow. Our policy freezes optional releases at zero remaining budget. What now?

1. Release because the alert cleared
2. Hold the optional release and record the overrun
3. Exclude the slow reads from the window

## Advanced

Recalculate the budget for a 98 percent objective using the same observations.
