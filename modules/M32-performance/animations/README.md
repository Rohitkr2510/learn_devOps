# Performance engineering and capacity planning simulation

Step through [the offline animation](../slides.html) with the arrow keys. Predict the outcome before the final step.

**Offer traffic** · `10 → 20 → 40 requests per second`

Each step schedules 20 reads of the local task list.

**Measure waiting** · `p95 = sorted sample 19 of 20`

The 95th percentile (p95) includes waiting behind earlier requests.

**Reserve room** · `20 × 0.8 = 16`

If 20 passes and 40 fails, reserving 20 percent of 20 gives a planning rate of 16 requests per second.
