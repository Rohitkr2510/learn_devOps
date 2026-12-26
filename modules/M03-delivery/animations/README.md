# From change to recovery simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Record** · `git commit`

Save a known working version of the task check.

**Release** · `python3 check.py`

A valid program can still print the wrong result.

**Recover** · `git restore --source=HEAD~1 check.py`

Recover the previous file inside the disposable repository and expect healthy.
