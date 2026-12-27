# M31 · Recovery rehearsal

## Assignment

Follow the [disaster recovery lesson](../../modules/M31-disaster-recovery/README.md). Record the last acknowledged write and the snapshot boundary. Plan a restore to a new database and identify which journal entries must be applied.

## Reference rehearsal

Follow the [shared setup](../README.md). Run `./devops prepare-recovery` once online to cache tools. Expect a preparation pass. At the repository root run `./devops capstone M31` in Bash.

Look for `Recovery rehearsal` in the saved timeline and `[PASS] Capstone M31` at the end. On failure, inspect the first failed check in that file before repeating preparation.

## Submit your evidence

Open the recovery report at the printed path. Compare expected and recovered records, elapsed time and unrecovered records. Include the certificate rotation and restricted reader checks in the handoff.

Include the timeline path and one condition that would stop a release. Take the [independent exam](../../exams/README.md) separately.
