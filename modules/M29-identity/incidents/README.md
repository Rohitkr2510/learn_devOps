# Incident drill

The task service needs a replacement certificate. Which action keeps the reader restricted?

Record the first symptom, your proposed action and the exact observation that would demonstrate recovery.

Read `scripts/recovery/identity.py`. Compare the policy paths for the two roles. Find the two separate checks for a valid identity and a forbidden operation. A forbidden response alone would leave you unsure whether the reader token was valid.
