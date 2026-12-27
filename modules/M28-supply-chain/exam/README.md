# M28 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M28` or select M28 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

A practice image contains a fake credential. How should you prepare a release?

1. Disable the detection rule
2. Rebuild from a clean base without the marker and rescan
3. Publish the flagged image unchanged

Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data. Run `bash modules/M28-supply-chain/exam/check.sh N` with your prediction in place of N. Look for `[PASS] M28`.

Explain why deleting a sensitive file in a later image layer would be insufficient. For a real exposed credential, start by revoking or rotating it through your organization’s incident process.
