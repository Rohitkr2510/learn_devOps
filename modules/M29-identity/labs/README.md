# Practice sequence

## Guided

**Authorize** · `reader → 403`

The reader has a valid identity but receives a forbidden response when attempting issuance.

**Rotate** · `tasks.test → new serial`

The issuer requests a new short-lived certificate for the same practice name. Its serial number must change.

**Verify** · `old revoked · new active`

The authority records the old certificate as revoked. Repeat the reader check to detect permission changes.

## Independent

Read `scripts/recovery/identity.py`. Compare the policy paths for the two roles. Find the two separate checks for a valid identity and a forbidden operation. A forbidden response alone would leave you unsure whether the reader token was valid.

## Advanced

Write a rotation checklist for a live service. Include installation of the replacement, a client connection test and an explicit retirement step. This lab verifies authority records. It does not switch a production server certificate.
