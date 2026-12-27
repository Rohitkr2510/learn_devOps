# M33 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M33` or select M33 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

A worker stops midway through a write. Which observation proves recovery here?

1. A replacement process started
2. The queue looks empty
3. Every original task has one matching result after redelivery

Use Bash at the repository root on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Run `./devops setup` once online for M32. Expect `[PASS] Installed app dependencies`. Both labs then run locally. Run `bash modules/M33-chaos/exam/check.sh N` with your prediction in place of N. Look for `[PASS] M33`.

Consider an email sent before commit. A rollback cannot recall it. Design a recipient that remembers previously processed task numbers.
