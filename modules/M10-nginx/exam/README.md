# M10 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M10` or select M10 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

Two task servers are ready. A third target is offline. Which upstream pool keeps both healthy servers working?

1. Only the offline target
2. Only server A
3. Servers A and B

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M10`. Explain the output in your own words.

Remove one healthy server and explain why status alone misses the loss.
