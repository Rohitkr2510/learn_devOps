# Rotate a service certificate

A certificate links a name to a public key. A certificate authority issues and revokes certificates. Role-based access control (RBAC) gives people and programs permissions according to their work. OpenBao manages the practice authority and its policies.

**Authorize** · `reader → 403`

The reader has a valid identity but receives a forbidden response when attempting issuance.

**Rotate** · `tasks.test → new serial`

The issuer requests a new short-lived certificate for the same practice name. Its serial number must change.

**Verify** · `old revoked · new active`

The authority records the old certificate as revoked. Repeat the reader check to detect permission changes.

## Interview questions

What distinguishes the new certificate from the original at the authority?

Why repeat the reader check after rotation?
