# Independent examinations

Each module from M00 to M35 has a separate scored attempt. Use the **Exams** page in the [dashboard](../00-start-here/07-dashboard.md) or run the terminal version. Both use the same local learning profile. Practice progress and exam results are separate.

## Take an exam

Use Bash at the repository root on Linux or macOS. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Finish the module prerequisites, including any Docker images it needs. Run `./devops doctor` and look for a pass beside the module.

```bash
./devops exam start M00
```

Expect six prompts. Enter a choice number for a single selection. Type the requested value for the configuration problem. For diagnosis and repair, enter all applicable numbers separated by spaces. Read the incident symptom and logs without using a hint. Select only the necessary changes.

Submission runs the selected action in a fresh, isolated copy of the module lab. The conceptual question and practical choices come from the module. Each exam adds a configuration problem, an independent incident from the simulator and an explanation choice. Readiness, safety and data assertions are enforced by the module verifier and the incident record comparison. M35 is the deployment exam. Its practical runs three local service replicas, checks task reads during rollback and compares every saved record.

## Understand your score

| Component | Points | What earns credit |
| --- | ---: | --- |
| Concept | 10 | Select the correct explanation of a principle |
| Configuration | 15 | Supply the exact requested number, path or setting |
| Practical | 25 | Pass the live module verifier in a fresh workspace |
| Troubleshooting | 35 | Identify the affected settings, apply only their repairs, pass probes and retain the records |
| Architecture | 15 | Choose the reason that justifies the design |

A pass requires at least 80, successful practical and incident checks, and intact data. The incident contributes only to troubleshooting. A missing dependency can prevent grading. Complete setup and try again. Wrong answers show which sections to review. Repeat without a limit.

```bash
./devops exam progress
```

Expect 36 rows showing attempts, best score and pass status for the current question version. A later unsuccessful attempt leaves an earlier pass on record. Results stay in the local SQLite database. The assessments are for self-study. The repository contains grading keys.

Continue with the [five capstone projects](../capstones/README.md).
