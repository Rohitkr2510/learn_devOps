# M19 · Repeatable deployment

## Assignment

Build the pipeline from [integration](../../modules/M16-integration/README.md) through [configuration](../../modules/M19-ansible/README.md). Record the promoted artifact and generate the inventory for web1 and web2. Predict how a broken candidate should affect the original record.

## Reference rehearsal

Follow the [shared setup](../README.md). Run `./devops prepare-delivery` once online to cache tools. Expect a preparation pass. At the repository root run `./devops capstone M19` in Bash.

Look for `changed=0` in the saved timeline and `[PASS] Capstone M19` at the end. On failure, inspect the first failed check in that file before repeating preparation.

## Submit your evidence

Match the promoted and deployed artifact identifiers. Confirm that the recovered task survives, the infrastructure plan is empty and each host reports zero changes on its second run.

Include the timeline path and one condition that would stop a release. Take the [independent exam](../../exams/README.md) separately.
