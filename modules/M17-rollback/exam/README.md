# M17 independent examination

Complete the [lesson prerequisites](../README.md). From the repository root in Bash run `./devops exam start M17` or select M17 on the dashboard under **Exams**. On Windows use Ubuntu. Expect six prompts followed by the practical check and a score out of 100.

Run `./devops exam progress` to inspect your saved result. See the [scoring guide](../../../exams/README.md) for the safety checks and retry rules.

## Optional practice

A new task service starts but its task list returns an error. How can you recover the original record?

1. Recreate the database with an empty volume
2. Restart the faulty image
3. Restore the previous application image and keep the database

From this module directory run `bash verify.sh N` with your choice number after the lesson prerequisites. Expect `[PASS] M17`. Explain the output in your own words.

Explain what could happen if a new release deletes an old database column.
