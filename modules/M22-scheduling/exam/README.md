# M22 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M22` or select M22 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

The pod stays Pending because no node matches training-pool=absent. How do you run it without discarding its data claim?

1. Remove the unnecessary selector
2. Delete the storage claim
3. Restart the same pending pod

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M22`. Explain the output in your own words.

Compare a stopped pod with a deleted claim. Which action risks the data?
