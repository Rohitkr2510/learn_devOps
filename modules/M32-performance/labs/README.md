# Practice sequence

## Guided

**Offer traffic** · `10 → 20 → 40 requests per second`

Each step schedules 20 reads of the local task list.

**Measure waiting** · `p95 = sorted sample 19 of 20`

The 95th percentile (p95) includes waiting behind earlier requests.

**Reserve room** · `20 × 0.8 = 16`

If 20 passes and 40 fails, reserving 20 percent of 20 gives a planning rate of 16 requests per second.

## Independent

Run three times. Record the first failing rate and choose a conservative rate using the lowest passing ceiling across runs.

## Advanced

Try an extra step of 25 in a private copy. Explain how a longer burst can change the result near saturation.
