# M29 · Rotate a service certificate

A certificate links a name to a public key. A certificate authority issues and revokes certificates. Role-based access control (RBAC) gives people and programs permissions according to their work. OpenBao manages the practice authority and its policies.

Imagine replacing a building pass. Giving a visitor permission to print passes would change who controls entry. The service needs a replacement pass while the visitor keeps exactly the same permissions.

## Before you begin

Continue from M28. Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data.

## Predict the outcome

The task service needs a replacement certificate. Which action keeps the reader restricted?

1. Issue with the issuer role, verify the new serial and revoke the old certificate
2. Keep the original certificate and call it rotated
3. Give the reader permission to issue certificates

Watch the [animated steps](slides.html). The commands in the illustrations describe the temporary lab. Use the launcher for the actual experiment.

## Read the evidence

This lab runs a temporary OpenBao development server inside a network-isolated container. Its short-lived issuer and reader tokens are generated for this run. The reader can read the public authority certificate. The issuer can request a certificate only through the configured role. No private keys or access tokens belong in your evidence.

**Authorize** · `reader → 403`

The reader has a valid identity but receives a forbidden response when attempting issuance.

**Rotate** · `tasks.test → new serial`

The issuer requests a new short-lived certificate for the same practice name. Its serial number must change.

**Verify** · `old revoked · new active`

The authority records the old certificate as revoked. Repeat the reader check to detect permission changes.

## Run the exercise

In the learning dashboard choose **Security and recovery**, open this module and start the lab. Select one response and verify. The terminal path uses a separate session.

```bash
./devops lab start M29
```

Expect three choices and a session path. Replace N with your chosen number.

```bash
./devops lab verify M29 --choice N
```

Read the evidence before the final `[PASS] Verified M29` or retry hint. Each attempt uses disposable resources. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M29
```

Expect the session to be removed. Docker keeps the prepared images.

## Independent investigation

Read `scripts/recovery/identity.py`. Compare the policy paths for the two roles. Find the two separate checks for a valid identity and a forbidden operation. A forbidden response alone would leave you unsure whether the reader token was valid.

## Take it further

Write a rotation checklist for a live service. Include installation of the replacement, a client connection test and an explicit retirement step. This lab verifies authority records. It does not switch a production server certificate.
