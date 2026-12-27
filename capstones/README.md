# Five capstone projects

Work from the repository root in Bash on Linux or macOS. On Windows use Ubuntu in Windows Subsystem for Linux (WSL). All projects use local resources and practice records. Start Docker for the first four projects. Run `./devops setup` once online and expect `[PASS] Installed app dependencies`. Complete the preparation in each project before running the whole sequence.

| Project | Build and prove |
| --- | --- |
| [M15 Local release](M15/README.md) | Retain a task after recreating a Compose stack |
| [M19 Repeatable deployment](M19/README.md) | Reverse a bad release and converge twice |
| [M23 Cluster delivery](M23/README.md) | Replace a pod and repair drift while serving traffic |
| [M31 Recovery rehearsal](M31/README.md) | Restore a clean database and reconcile writes |
| [M35 Production simulation](M35/README.md) | Recover simultaneous failures and test prevention |

Run `./devops capstone all` to execute the five reference rehearsals in order. Expect five lines beginning with `[PASS] Capstone`. Each includes the path to a separate local timeline. The sequence stops on failure. Inspect the timeline and retry just that project. Keep the evidence alongside your own decisions and incident report. Running a reference rehearsal does not award an exam pass.
