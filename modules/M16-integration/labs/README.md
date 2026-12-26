# Practice sequence

## Guided

**Build** · `docker build`

A disposable image contains the changed task service. No release tag exists yet.

**Test** · `POST /tasks → 200`

The client expects 201 for a newly created record. A healthy process can still break that promise.

**Promote** · `docker tag`

The corrected image returns 201 and the saved row. Both tags must point to the same image identifier.

## Independent

A task creation request returns 200 instead of the promised 201. How should the pipeline react?

1. Accept any successful response
2. Repair the contract and retest before promotion
3. Publish before running tests

## Advanced

Return 201 but omit the saved row. Which assertion should fail?
