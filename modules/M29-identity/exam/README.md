# M29 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M29` or select M29 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

The task service needs a replacement certificate. Which action keeps the reader restricted?

1. Issue with the issuer role, verify the new serial and revoke the old certificate
2. Keep the original certificate and call it rotated
3. Give the reader permission to issue certificates

Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data. Run `bash modules/M29-identity/exam/check.sh N` with your prediction in place of N. Look for `[PASS] M29`.

Write a rotation checklist for a live service. Include installation of the replacement, a client connection test and an explicit retirement step. This lab verifies authority records. It does not switch a production server certificate.
