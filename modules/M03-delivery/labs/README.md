# Practice sequence

## Guided

**Record** · `git commit`

Save a known working version of the task check.

**Release** · `python3 check.py`

A valid program can still print the wrong result.

**Recover** · `git restore --source=HEAD~1 check.py`

Recover the previous file inside the disposable repository and expect healthy.

## Independent

A new release compiles but returns broken. How do you restore service?

1. Keep retrying the same build
2. Restore the last healthy revision
3. Delete the history

## Advanced

Add a test that rejects broken before release.
