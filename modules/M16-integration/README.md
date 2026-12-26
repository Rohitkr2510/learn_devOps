# M16 · Continuous integration

Continuous integration (CI) runs checks whenever a change enters a shared project. An image tag is a movable label. Promote the exact package that passed the checks so another build cannot change what you ship.

## Before you begin

Build on M15. Use Bash on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL) instead of PowerShell. Work from the repository root. Tools for this lesson include bash, python3, docker. Start Docker with Compose 2.23.1 or newer. Run `./devops prepare-delivery` once while online to cache the application and delivery tools.

## Predict the result

A task creation request returns 200 instead of the promised 201. How should the pipeline react?

1. Accept any successful response
2. Repair the contract and retest before promotion
3. Publish before running tests

Watch the [animated steps](slides.html) before you decide. These examples describe the practice environment. Use the launcher below to run them safely.

## Follow the evidence

**Build** · `docker build`

A disposable image contains the changed task service. No release tag exists yet.

**Test** · `POST /tasks → 200`

The client expects 201 for a newly created record. A healthy process can still break that promise.

**Promote** · `docker tag`

The corrected image returns 201 and the saved row. Both tags must point to the same image identifier.

## Run your experiment

In the dashboard choose Lab, start the workspace, select a response and verify. In a terminal start a separate session with the following command.

```bash
./devops lab start M16
```

Expect three numbered choices and a session path. Replace N below with your prediction.

```bash
./devops lab verify M16 --choice N
```

Expect evidence followed by `[PASS] Verified M16` on success. On failure compare the output with your prediction and try another choice. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M16
```

Expect the practice session to be removed. Only the dashboard records course progress.

## Explain your decision

Why avoid rebuilding after the tests pass?

Check the status and read the task back. Compare image identifiers after promotion to prove which bytes were tested.

For a deeper exercise, inspect `lab/run.py` in this lesson folder. Return 201 but omit the saved row. Which assertion should fail?

## Trace the contract

Read `lab/contract.py`. A contract is a promise between the server and the program calling it. Here a client sends a creation request with the web method POST. The server must return 201 and store the task so a read request using GET finds it. The exercise changes just the response code in a temporary copy of the service. The broken test exits with 42. That number is a convention for this exercise.

Find the two lines beginning with Creation status in the successful verification output. Explain why 200 might look fine to a general health check. The final Promoted line shows which tested image could be released. Cleanup removes the practice tag.
