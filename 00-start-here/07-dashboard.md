# Use the local learning dashboard

The dashboard puts 16 beginner lessons, four delivery lessons, four cloud lessons, four observability lessons, four security and recovery lessons and four original lessons, animated slides and practice labs in your browser. It runs on your own computer. There is one local learner profile per checkout. No sign-in or cloud subscription is needed.

## First launch

Start in the repository root in Bash. On Windows, use Ubuntu under Windows Subsystem for Linux 2 (WSL2). See [local setup](03-setup-local.md) for Python 3.12 or newer, Git and the lab tools. Install [Node.js](https://nodejs.org/) with its package manager, npm. Node.js 22.12 or newer is recommended for the frontend build.

```bash
python3 --version
node --version
npm --version
```

Expect three version numbers. In Ubuntu, install Node.js inside Linux if the Windows installation is unavailable. Use a single environment for the frontend build.

```bash
./devops setup
./devops build-dashboard
./devops start
```

If [the runner](06-local-runner.md) already has working Python dependencies, skip setup. The first build downloads the locked frontend dependencies into `platform/frontend/node_modules` and produces local files in `platform/frontend/dist`. The build replaces that dependency directory. Expect output like this.

```text
[PASS] Installed app dependencies in .../venv
[PASS] Dashboard built. Run ./devops start.
INFO:     Uvicorn running on http://127.0.0.1:8765 (Press CTRL+C to quit)
```

Open `http://127.0.0.1:8765` in your browser and leave the terminal running. On later visits, run only `./devops start`. Rebuild after frontend changes. Lessons, slides, fonts and progress are local after setup. Docker may need to download images on the first run.

## Finish one module

1. Choose **Start lesson** on Overview. Use the section list or **Next section**. On the final section choose **Finish lesson & open lab**.
2. Choose **Start lab**. The output includes the folder of your disposable working copy. Use that folder for experiments. The commands in the lesson also work independently of the dashboard.
3. Choose **Verify**. Look for a green **Passed** label and individual check results. A failed verification leaves the session available. Use **Troubleshooting**, fix the problem and try again.
4. Choose **Stop** and confirm. This removes the session’s files and services. **Reset** removes them and starts over. Save any edits you want to keep outside the session first. Both actions preserve course progress.
5. Return to **Overview**. One finished lesson and one passed lab count as two of eight steps, or 25%. Reading alone earns one step. Visiting a tab never marks it complete.

## Simulations and quizzes

Select **Simulation** in any module. Animate a log pipeline, a Git merge, a web request or the Docker lifecycle. Use the step arrows or choose a stage directly. These illustrations do not run commands.

In the new labs, start the workspace, select a proposed repair and choose **Verify**. Read the evidence before retrying. Stop the session when you finish. For M10, M14 and M15 run `./devops prepare-offline` first and look for `[PASS] Offline images ready`. The independent PostgreSQL project needs a separate first build.

M20 uses temporary local identities. Before M21 through M23 follow [cluster setup](06-local-runner.md#cloud-and-kubernetes) on Linux or Ubuntu in WSL2. Each verification creates a private cluster and can take several minutes. The result panel shows evidence after cleanup.

For M24–M27 run `./devops prepare-observability` once from the repository root in Bash and expect `[PASS] Observability tools ready`. Choose a response in **Lab** and verify. The **Incident evidence** panel shows timing bars, a trace identifier and the measured error budget. **Lab activity** keeps the result after Stop. Each verification generates new traffic. For a live view follow [Observe a slow task](06-local-runner.md#observe-a-slow-task).

For M32–M35 choose **Performance and chaos**. Open **Incidents** for [scored practice](../incidents/README.md). Search by number or symptom. Select the affected settings and repairs, request verification and choose **Run response**. Expect up to 80 automatic points and a 20-point written review.

For M28–M31 open **Security and recovery**. In Bash run `./devops prepare-recovery` at the repository root and expect `[PASS] Recovery tools ready`. Start a lab, predict the correct action and verify. M31 deliberately removes its practice service and database. The results include recovery time and missing records. Run the [combined rehearsal](06-local-runner.md#security-and-recovery) from your terminal for saved reports.

Under **Exams**, select M00 through M35. Answer the six prompts and choose **Submit exam**. Expect a score and review topics after a fresh practical run. See [exam grading](../exams/README.md) and the [capstone runbooks](../capstones/README.md).

Under **Quiz**, choose Beginner, Intermediate or Advanced. M00–M35 have one question per level. Modules 01–03 have three questions per level. Module 04 has 20 across its three levels. Use **Show hint**, select one answer per question, then choose **Check answers**. A score of at least 80% passes. Review the correct answers and explanations. Choose **Try again** for a fresh attempt with no retry limit.

The same browser tab keeps unfinished answers across reloads. Submitted results are saved in SQLite. Recent attempts lets you reopen the last ten reviews for that activity version. Your best score survives a lower retry. The dashboard shows quiz passes out of 12 separately from the original eight reading and lab steps.

Open the [Docker workshop](../modules/04-docker-and-containers/workshop.md) to prepare the images, practice recovery and sit the independent exam. Quizzes and simulations work without Docker after building the dashboard.

## Continue later

- **Overview** resumes the most recent unfinished module at the saved tab, lesson section or slide. After completing it, the next unfinished module is suggested.
- **Curriculum** opens any lesson, slide deck, lab or troubleshooting guide directly. Choose **Beginner path** for M00–M15, **Delivery and automation** for M16–M19, **Cloud and Kubernetes** for M20–M23, **Observability and reliability** for M24–M27, **Security and recovery** for M28–M31, **Performance and chaos** for M32–M35 or **Original labs** for 01–04. The paths keep separate progress. For example, M04 teaches permissions and 04 teaches Docker. The [expanded roadmap](../PLATFORM-ROADMAP.md) tracks future content separately.
- **Lab activity** shows the most recent 50 dashboard actions. Expand a row for the output. The database keeps older attempts too. Standalone terminal runs are separate.
- Use the moon or sun button to switch themes. Changes apply to the dashboard. Each embedded slide deck retains its original styling.

Before closing the server, stop any active labs you no longer need. Closing a browser tab or pressing Ctrl+C in the server terminal leaves sessions available for the next visit. In particular, Docker containers may continue to use resources. Reopen the dashboard to stop them. The runner’s plain `./devops stop` targets its default terminal session.

## Local files and privacy

SQLite stores your theme, reading position, verification results and command output in a database file named `learning.sqlite3` in the [runner state directory](06-local-runner.md#limits-and-recovery). The directory is specific to this checkout. Back up the file with the server stopped before moving the checkout. Lesson changes can start a new progress version. Do not paste secrets into lab files or logs.

The service listens only on the local computer. Keep it private. It runs the four approved actions using trusted repository scripts and the same permissions as your terminal. It does not provide an interactive host shell.

## Common problems

| Symptom | What to do |
| --- | --- |
| The address is already in use | Run `./devops start --port 8766` and open the new address printed in the terminal. |
| Missing packages or build files | Run the setup and build commands above, then restart the server. |
| A lab fails to start | Run `./devops doctor` and check the relevant module. Use Docker for 04, M10 and M14–M19. For M16–M19 run `./devops prepare-delivery` and expect `[PASS] Delivery tools ready`. |
| A saved session has stopped responding | Review the log and save any work you want to keep. Choose **Reset** to restore the original lab. |
| A second tab shows old results | Refresh the page after the action completes. |
