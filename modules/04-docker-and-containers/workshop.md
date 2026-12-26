# Docker workshop

Use the [local dashboard](../../00-start-here/07-dashboard.md) to practice running and recovering the task app. A container is a working instance of an image. Think of an image as a recipe you can reuse even after you throw away a batch. Removing the container leaves the image available.

## Prepare once while connected

The quizzes, incident cases and animations need only the built dashboard. For the three live exercises and exam, start Docker Engine with its Compose plugin. You do not need a cloud account or paid subscription.

Run these commands from the repository root in Bash on Linux or macOS. On Windows, open Ubuntu under Windows Subsystem for Linux 2 (WSL2) first. If you already use the dashboard, stop its server with Ctrl+C before rebuilding. Skip Python setup if you have already installed its dependencies.

```bash
./devops setup
./devops build-dashboard
./devops prepare-offline
./devops start
```

Expect a successful build, then lines like these. The letters and numbers after `pilot-` depend on the app files.

```text
[PASS] Dashboard built. Run ./devops start.
[PASS] Offline images ready: learn-devops-api:pilot-... and nginx:1.30-alpine
Uvicorn running on http://127.0.0.1:8765
```

The preparation command builds the app image when needed and saves Nginx locally. Later, keep Docker running and start the server with `./devops start`. The workshop uses the local images with downloads and builds disabled. Reconnect and repeat preparation if you change the app, its requirements or Dockerfile, or remove the images. A portable installer for a new disconnected computer is a later milestone.

## Explore the lifecycle

Open Module 04 → **Simulation**. Use **Play**, pause on **Running**, change speed or jump between states. Predict which transitions preserve a task before reading the caption. Commands in this animation are illustrations. They do not operate Docker.

```text
Image → Created → Running → Paused → Resumed → Exited → Removed
                     │                  │
                     └─ same process ────┘
```

The diagram shows one path. A resumed container is running again. You can also stop a running container without pausing it. The app keeps tasks in process memory, so stopping the app loses them.

## Try three live labs

Choose **Open workshop** on Overview. Each run creates its own temporary Docker resources. Use the supplied controls, then select **Run lab**. Leave your existing containers alone.

| Exercise | Your task | Evidence of success |
| --- | --- | --- |
| Container lifecycle | Arrange four Docker commands in order. Use **Clear** to start over. | Four observed states ending in removal |
| Connect the proxy | Select the service name and port that Nginx should call. | A health request returns 200 through Nginx |
| Recover a service | Choose what to restart after the proxy stops. | Requests work and the original task remains |

Use **Show hint** if stuck. Try deliberately choosing the wrong backend port. A 502 response means the proxy could not get a valid response from its upstream service. Read the feedback, select **Try again** and repair the route. See [troubleshooting](troubleshooting.md) for the original manual drills.

## Diagnose incidents and take the exam

**Incident simulator** presents five simulated reports. Inspect the evidence for a crashing process, an occupied port, denied file access, a missing setting and an unreachable backend. Choose one response per case. Four correct answers out of five pass. These cases do not inject faults into the host.

For **Practical exam**, configure a fresh deployment independently. Select the upstream host, port and recovery action. Submit once per attempt. The runner checks the public route, private route denial, service recovery and task preservation. All four must pass. For example, restoring availability while losing the task earns 75% and requires another attempt. An invalid route can prevent later checks from running.

The runner stops and removes its temporary containers and network after a live attempt. Prepared images remain cached. If the regular **Lab** tab has a separate session, use **Stop** there to clean it up. Resetting or stopping that session preserves your workshop results.

## Review progress

Module 04 → **Quiz** has six beginner, seven intermediate and seven advanced questions. Answer every question to submit. Review each explanation and retry as often as needed. The passing threshold is 80% before rounding. Docker workshop progress is separate from the three quiz levels.

Scores are calculated by the local learning service. SQLite stores every submitted attempt and the best score for each activity version. The dashboard shows the ten most recent reviews per activity. Cancelled runs and infrastructure errors are not scored. The independent exam uses preset configuration choices and real service checks. It is a practice assessment, not a certification.
