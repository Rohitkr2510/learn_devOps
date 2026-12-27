# M21 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M21` or select M21 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

One replica should be running. Which action demonstrates automatic replacement while keeping the desired count at one?

1. Delete the Deployment
2. Delete just the managed pod
3. Scale the Deployment to zero

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M21`. Explain the output in your own words.

Scale to two replicas and record whether a probe succeeds during replacement.
