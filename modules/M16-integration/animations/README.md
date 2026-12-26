# Continuous integration simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Build** · `docker build`

A disposable image contains the changed task service. No release tag exists yet.

**Test** · `POST /tasks → 200`

The client expects 201 for a newly created record. A healthy process can still break that promise.

**Promote** · `docker tag`

The corrected image returns 201 and the saved row. Both tags must point to the same image identifier.
