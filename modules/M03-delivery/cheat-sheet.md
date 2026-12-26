# From change to recovery

DevOps connects development and operations. A commit records a change. A test checks its behaviour before release. A health check observes it after release.

**Record** · `git commit`

Save a known working version of the task check.

**Release** · `python3 check.py`

A valid program can still print the wrong result.

**Recover** · `git restore --source=HEAD~1 check.py`

Recover the previous file inside the disposable repository and expect healthy.

## Interview practice

Which step records a revision?

Why keep a health probe after a successful build?

A rollback restores service. Preserve the failed revision for diagnosis and add a regression test.
