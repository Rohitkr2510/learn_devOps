# M15 · Local release

## Assignment

Use the [Compose lesson](../../modules/M15-compose/README.md) to design a release that keeps customer tasks outside the replaceable service. Sketch the proxy, service and volume. From a clean checkout record a task identifier, recreate both containers and compare the returned list.

## Reference rehearsal

Follow the [shared setup](../README.md). Run `./devops prepare-offline` once online to cache tools. Expect a preparation pass. At the repository root run `./devops capstone M15` in Bash.

Look for `After recreation` in the saved timeline and `[PASS] Capstone M15` at the end. On failure, inspect the first failed check in that file before repeating preparation.

## Submit your evidence

Compare the created task with the recovered row. Explain which mount must survive replacement and what removing the volume would do.

Include the timeline path and one condition that would stop a release. Take the [independent exam](../../exams/README.md) separately.
