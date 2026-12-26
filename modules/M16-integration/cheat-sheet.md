# Continuous integration

Continuous integration (CI) runs checks whenever a change enters a shared project. An image tag is a movable label. Promote the exact package that passed the checks so another build cannot change what you ship.

**Build** · `docker build`

A disposable image contains the changed task service. No release tag exists yet.

**Test** · `POST /tasks → 200`

The client expects 201 for a newly created record. A healthy process can still break that promise.

**Promote** · `docker tag`

The corrected image returns 201 and the saved row. Both tags must point to the same image identifier.

## Interview practice

What should block a release?

Why avoid rebuilding after the tests pass?

Check the status and read the task back. Compare image identifiers after promotion to prove which bytes were tested.
