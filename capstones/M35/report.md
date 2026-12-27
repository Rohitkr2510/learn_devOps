# Order service incident report

## Impact

Record the original order count, successful and failed reads, and any missing or changed records.

## Timeline

| Event | Elapsed seconds | Evidence |
| --- | ---: | --- |
| Baseline | | |
| Two failures detected | | |
| Three stable copies ready | | |
| Candidate rejected | | |
| Records verified | | |

## Decisions

Explain why the surviving process remained in service. Which observation ruled out relying on process health alone?

## Prevention

Name an owner for the task-read gate. Describe the regression test and its expected failure. Include the two timeline paths and any differences between runs.
