# Rotate a service certificate simulation

Step through [the offline animation](../slides.html) with the arrow keys. Predict the outcome before the final step.

**Authorize** · `reader → 403`

The reader has a valid identity but receives a forbidden response when attempting issuance.

**Rotate** · `tasks.test → new serial`

The issuer requests a new short-lived certificate for the same practice name. Its serial number must change.

**Verify** · `old revoked · new active`

The authority records the old certificate as revoked. Repeat the reader check to detect permission changes.
