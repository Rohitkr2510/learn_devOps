# M32 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M32` or select M32 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

The 95th percentile exceeds 150 milliseconds. What should you use for a first capacity estimate?

1. The fastest single response
2. The highest tested rate that still meets the target
3. The first rate above the limit

Use Bash at the repository root on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Run `./devops setup` once online for M32. Expect `[PASS] Installed app dependencies`. Both labs then run locally. Run `bash modules/M32-performance/exam/check.sh N` with your prediction in place of N. Look for `[PASS] M32`.

Try an extra step of 25 in a private copy. Explain how a longer burst can change the result near saturation.
