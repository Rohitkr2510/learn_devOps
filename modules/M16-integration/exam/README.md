# M16 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M16` or select M16 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

A task creation request returns 200 instead of the promised 201. How should the pipeline react?

1. Accept any successful response
2. Repair the contract and retest before promotion
3. Publish before running tests

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M16`. Explain the output in your own words.

Return 201 but omit the saved row. Which assertion should fail?
