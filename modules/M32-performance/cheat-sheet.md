# Performance engineering and capacity planning

Capacity is the traffic a service can handle while meeting a target. Measure the slow end of response times as demand rises.

**Offer traffic** · `10 → 20 → 40 requests per second`

Each step schedules 20 reads of the local task list.

**Measure waiting** · `p95 = sorted sample 19 of 20`

The 95th percentile (p95) includes waiting behind earlier requests.

**Reserve room** · `20 × 0.8 = 16`

If 20 passes and 40 fails, reserving 20 percent of 20 gives a planning rate of 16 requests per second.

## Interview questions

What does traffic rate count?

Why reserve room below measured capacity?
