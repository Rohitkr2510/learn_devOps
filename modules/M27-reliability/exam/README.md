# M27 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M27` or select M27 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

The target is 99 percent within 250 milliseconds. Two of 100 reads were slow. Our policy freezes optional releases at zero remaining budget. What now?

1. Release because the alert cleared
2. Hold the optional release and record the overrun
3. Exclude the slow reads from the window

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M27`. Explain the output in your own words.

Recalculate the budget for a 98 percent objective using the same observations.
