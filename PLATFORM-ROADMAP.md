# DevOps Zero to Production

[Repository milestones](ROADMAP.md) · [Current work](STATE.md) · [Terms](GLOSSARY.md)

Development and operations (DevOps) teams build, release and maintain software together. Follow one task from a laptop to a simulated production outage. Start at M00 with no prior experience. Each row builds on the previous row. Use the proof column as an independent exercise after the guided lab.

**Planning baseline** — 36 modules across nine levels. M00–M35 are available for guided practice. These links indicate implementation. Full certification is tracked separately. Existing lessons remain available. When a module passes the [release checks](#module-release-checks), replace the status with a link to the verification results and update the two trackers above.

## Existing work and stable links

Use M-prefixed keys in future learning paths and saved progress. Keep the original folder names and numeric lab commands. For example, legacy 04 opens Docker, while M04 teaches Linux. Record the key, folder, prerequisites and required services in module metadata. Test both routes before switching navigation.

| Current material | Expanded coverage to reuse |
| --- | --- |
| [Start here](00-start-here/) | M00–M03 setup and orientation |
| [01 Linux](modules/01-linux-and-shell/) | M01 and M04–M07 |
| [02 Git](modules/02-git-and-github/) | M12 |
| [03 Networking](modules/03-networking-and-web/) | M02 and M08–M10 |
| [04 Docker](modules/04-docker-and-containers/) | M14–M15 reference implementation |
| [Sample application](app/) | M13 and every subsequent deployment |
| Planned 05–08 | M16–M17 delivery, M18–M19 automation, M20 cloud, M21–M22 clusters |
| Planned 09–12 | M23 GitOps (Git controls deployments), M24–M27 reliability, M28–M29 security, M30–M35 recovery and capstones |

## Curriculum

### Level 0 — Absolute Beginner

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M00 | How computers work | Inspect processor, working memory, disk and processes | Identify the busiest process and record memory and disk headroom | [Practice](modules/M00-computer/README.md) |
| M01 | Operating systems and terminal | Navigate and manage files | Recover a misplaced file in a practice directory and verify its contents | [Practice](modules/M01-terminal/README.md) |
| M02 | How the internet works | Trace a browser request | Separate a name lookup failure from a stopped web service | [Practice](modules/M02-internet/README.md) |
| M03 | DevOps fundamentals | Understand a complete deployment lifecycle | Trace a change from commit through testing, release and recovery | [Practice](modules/M03-delivery/README.md) |

**Level challenge** — A teammate cannot open the local app. Identify the failing step and explain what to check next.

### Level 1 — Linux and System Administration

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M04 | Linux essentials | Files, users and permissions | Repair a denied file read while keeping other users out | [Practice](modules/M04-permissions/README.md) |
| M05 | Linux administration | Services, processes and systemd | Restart a failed practice service and find the reason in its journal | [Practice](modules/M05-services/README.md) |
| M06 | Bash scripting | Automated backup and log rotation | Restore a backup after two scheduled runs and check retention | [Practice](modules/M06-backups/README.md) |
| M07 | Linux troubleshooting | Processor, memory, disk and inode problems | Distinguish exhausted file entries from exhausted disk space | [Practice](modules/M07-storage/README.md) |

**Level challenge** — A service has stopped responding during peak traffic.

### Level 2 — Networking and Programming

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M08 | Transmission Control Protocol (TCP), Internet Protocol (IP), Domain Name System (DNS) and routing | Diagnose connectivity failures | Locate a bad route, wrong address or closed port with evidence | [Practice](modules/M08-routing/README.md) |
| M09 | Hypertext Transfer Protocol (HTTP), secure HTTP (HTTPS) and Transport Layer Security (TLS) | Configure local certificates | Fix a certificate name mismatch without disabling verification | [Practice](modules/M09-certificates/README.md) |
| M10 | Nginx and load balancing | Route traffic between services | Remove an unhealthy upstream and demonstrate successful requests | [Practice](modules/M10-nginx/README.md) |
| M11 | Python for DevOps | Build automation and monitoring scripts | Return a failing exit code on timeout and pass after recovery | [Practice](modules/M11-monitor/README.md) |

**Level challenge** — Users are receiving intermittent 502 errors.

### Level 3 — Development and Containers

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M12 | Git and branching | Resolve conflicts and recover commits | Recover a lost change and merge both contributors’ edits | [Practice](modules/M12-branches/README.md) |
| M13 | Application architecture | Build and test the FastAPI application programming interface (API) | Create a task, restart the service and read the same task back | [Practice](modules/M13-architecture/README.md) |
| M14 | Docker internals | Build optimized container images | Compare image sizes and show the app runs without administrator rights | [Practice](modules/M14-images/README.md) |
| M15 | Docker Compose | Deploy a multi-service application | Rebuild the stack and prove saved tasks survive | [Practice](modules/M15-compose/README.md) |

**Level challenge** — An application works on a developer's laptop but fails inside a container.

### Level 4 — Continuous Integration, Continuous Delivery and Infrastructure Automation

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M16 | Continuous integration | Build a local automated pipeline | Block a broken change and produce a tested image after repair | [Practice](modules/M16-integration/README.md) |
| M17 | Continuous delivery | Implement deployment and rollback | Revert a faulty release while preserving a previously saved task | [Practice](modules/M17-rollback/README.md) |
| M18 | OpenTofu / Terraform concepts | Provision reproducible infrastructure | Correct configuration drift and show a second plan proposes no changes | [Practice](modules/M18-opentofu/README.md) |
| M19 | Ansible | Configure multiple local Linux machines | Run twice and show zero changes on the second run | [Practice](modules/M19-ansible/README.md) |

**Level challenge** — A deployment introduces a regression and must be rolled back safely.

### Level 5 — Cloud and Kubernetes

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M20 | Cloud architecture | Simulate storage, networking and access control | Allow one local identity to read a stored object and deny another | [Practice](modules/M20-cloud/README.md) |
| M21 | Kubernetes fundamentals | Deploy a local Kubernetes in Docker (Kind) cluster | Delete a practice pod and observe its replacement becoming ready | [Practice](modules/M21-kubernetes/README.md) |
| M22 | Kubernetes administration | Configure storage, networking and scheduling | Explain a pending workload and show storage survives rescheduling | [Practice](modules/M22-scheduling/README.md) |
| M23 | Helm and GitOps | Automate deployment using Argo Continuous Delivery (Argo CD) | Change live configuration and watch Argo CD restore the Git version | [Practice](modules/M23-gitops/README.md) |

**Level challenge** — Kubernetes workloads are stuck in Pending, CrashLoopBackOff or OOMKilled (out of memory) states.

### Level 6 — Observability and Site Reliability Engineering

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M24 | Monitoring | Prometheus and Grafana | Trigger an alert with test traffic and show it clears | [Practice](modules/M24-metrics/README.md) |
| M25 | Centralized logging | Loki and Grafana Alloy | Follow one request across proxy and application logs | [Practice](modules/M25-logging/README.md) |
| M26 | Distributed tracing | OpenTelemetry and Tempo | Find the slowest operation in a trace and measure the improvement | [Practice](modules/M26-tracing/README.md) |
| M27 | Site reliability engineering | Service level indicators (SLIs), service level objectives (SLOs), alerting and error budgets | Calculate the remaining error budget and justify a release decision | [Practice](modules/M27-reliability/README.md) |

**Level challenge** — Application latency increases from 100 milliseconds to 8 seconds without an obvious error.

### Level 7 — Security and Reliability

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M28 | Development, security and operations (DevSecOps) | Secret detection, image scanning and software bills of materials (SBOMs) | Reject a synthetic secret and produce a clean image inventory after repair | [Practice](modules/M28-supply-chain/README.md) |
| M29 | Identity and secrets management | OpenBao, role-based access control (RBAC) and certificate rotation | Rotate a test certificate and confirm a restricted role remains blocked | [Practice](modules/M29-identity/README.md) |
| M30 | Database operations | PostgreSQL backups, recovery and replication | Restore a backup to a fresh instance and compare rows with the source | [Practice](modules/M30-database/README.md) |
| M31 | Disaster recovery | Restore a failed application and its data | Rebuild after simulated deletion and measure downtime and data loss | [Practice](modules/M31-disaster-recovery/README.md) |

**Level challenge** — Recover from an accidental database deletion using verified backups.

### Level 8 — Advanced Production Engineering

| Key | Topic | Guided lab | Independent proof | Status |
| --- | --- | --- | --- | --- |
| M32 | Performance engineering | Load testing and capacity planning | Identify the traffic rate where response times exceed the target | [Practice](modules/M32-performance/README.md) |
| M33 | Chaos engineering | Controlled dependency and service failures | Stop a disposable worker and prove queued tasks finish once after restart | [Practice](modules/M33-chaos/README.md) |
| M34 | Platform engineering | Build a self-service deployment platform | Deploy a second instance from a template and remove only that instance | [Practice](modules/M34-platform/README.md) |
| M35 | Final production capstone | Operate and recover a complete platform | Resolve concurrent faults, verify data and publish a recovery timeline | [Practice](modules/M35-production/README.md) |

**Level challenge** — Resolve multiple simultaneous failures without step-by-step instructions.

## Delivery sequence

Plan for one part-time contributor over roughly 44 weeks (8–12 months). These estimates include the prototype. Re-estimate after measuring Docker authoring and testing time. Dependencies run from top to bottom. Keep the existing release tags separate from these work packages.

| Package | Weeks | Scope | Evidence required to close |
| --- | --- | --- | --- |
| P01 | 1–2 | Audit legacy 01–04 | Fresh setup, verification twice with existing data, safe cleanup and documented hardware baseline |
| P02 | 3–5 | Local command-line interface (CLI) and lab runner | Two isolated runs survive a port collision, timeout and reset without affecting unrelated resources |
| P03 | 6–8 | Dashboard and saved progress | Resume the same lesson after restart and retain results across lab resets |
| P04 | 9–11 | Quizzes, animations and Docker pilot | Complete the Docker pilot offline, including a failed attempt, hint, retry and independent exam |
| P05 | 12–15 | M00–M15 | A new learner can reach a working multi-service app using both legacy links and the new path |
| P06 | 16–19 | M16–M19 | Repeat provisioning, reject a broken build and roll back a release |
| P07 | 20–24 | M20–M23 | Rebuild a local cluster from Git and recover a failed deployment |
| P08 | 25–28 | M24–M27 | Connect an alert to logs and traces, then explain the reliability impact |
| P09 | 29–32 | M28–M31 | Restore verified records with restricted access and rotated test credentials |
| P10 | 33–38 | M32–M33 and incident library | Replay all 120 faults from clean fixtures and check cleanup after interruption |
| P11 | 39–41 | M34–M35, five capstones and all exams | Score 36 independent exams and reproduce the final recovery from a runbook |
| P12 | 42–44 | Offline distribution and final testing | Install on a clean disconnected machine, complete each supported path and reconcile the target counts |

### First 30 days

Treat these as early experiments. The full acceptance checks above stay open until tested. In week one, fix the Docker check that deletes a fixed task. Capture the identifier returned on creation, read and compare the record, delete only that record and confirm it is gone. Save failure logs before teardown.

#### Week 1 — Strengthen the foundation

- [x] Audit all existing modules.
- [x] Update README with accurate completion statuses.
- [x] Make local setup the primary learning path.
- [x] Update ROADMAP.md and STATE.md.
- [x] Create a standardized module template.
- [x] Improve verification and cleanup scripts.
- [x] Add local smoke tests.
- [x] Define supported hardware profiles.

[Read the P01 audit and measured hardware limits](00-start-here/P01-audit.md).

#### Week 2 — Build the local lab engine

- [x] Create the `./devops` CLI.
- [x] Implement `doctor`, `lab start`, `lab verify` and `lab reset`.
- [x] Add module metadata using YAML (YAML Ain’t Markup Language).
- [x] Implement isolated lab environments.
- [x] Add automatic port detection.
- [x] Add resource limits and timeout handling.

[Run P02 locally](00-start-here/06-local-runner.md) for Modules 01–04. See the [dashboard](00-start-here/07-dashboard.md), [incident practice](incidents/README.md), [exams](exams/README.md) and [capstones](capstones/README.md).

#### Week 3 — Build the dashboard

- [x] Create the React frontend.
- [x] Create FastAPI learning backend.
- [x] Add SQLite progress tracking.
- [x] Display existing Markdown lessons.
- [x] Integrate existing HyperText Markup Language (HTML) animations.
- [x] Implement quiz functionality in P04.
- [x] Provide dark and light themes.

[Run the P03 dashboard](00-start-here/07-dashboard.md). It uses a single local learner profile and tracks reading and lab verification. P04 adds separate quiz and workshop results.

#### Week 4 — Complete the Docker prototype

Use legacy 04 as the reference for M14 and M15. Start with a crash, a port conflict, denied file access, a missing setting and an unreachable upstream.

- [x] Interactive container lifecycle animation.
- [x] Three hands-on labs.
- [x] Five simulated production incidents.
- [x] Twenty conceptual questions.
- [x] One independent practical exam.
- [x] Automated scoring.
- [x] Progress tracking.
- [x] Offline execution.
- [x] Tested reset and cleanup.

[Open the Docker pilot guide](modules/04-docker-and-containers/workshop.md). Live attempts use cached images after one connected setup. Disconnected installation on a new machine remains P12 work.

On days 29–30, repeat the pilot with networking disabled, record resource usage and revise P02–P05 estimates. Retain the existing verification scripts as entry points.

## Module release checks

- [ ] Explain a real problem in plain language. Show a captioned animation, ask for a prediction and compare it with a guided run.
- [ ] Keep `README.md`, offline `slides.html`, `lab/`, `solution/`, `troubleshooting.md`, `verify.sh` and `cleanup.sh`. Add `module.yaml`, prerequisites, concepts, a printable cheat sheet and interview questions.
- [ ] Add guided, independent and advanced tasks under `labs/`, simulations under `animations/`, faults under `incidents/`, three quiz difficulties under `quizzes/` and independent instructions and checks under `exam/`.
- [ ] Include expected output, common mistakes, Windows PowerShell differences and a Bash path for Linux, macOS and Windows Subsystem for Linux 2 (WSL2). Define new terms in the glossary.
- [ ] Break a disposable service, investigate, fix, verify, take the quiz and complete an unseen challenge. Test both failure and success, reset twice and check that unrelated data survives.
- [ ] Record the tested platform, resource use, offline result and assessment evidence before unlocking the next module.

## Platform design and acceptance tests

Keep the learning software in `platform/` separate from the learner’s `app/`. Add directories only when they have working content.

1. **Lab engine.** Build a Python launcher over Docker Compose, with Podman as a compatibility target. Proposed commands are design examples. In Bash or WSL2, `./devops doctor` should report missing tools and ports, `setup` should prepare dependencies, `start` should print a local address and `modules` should list available lessons. Test a PowerShell launcher before advertising native Windows support.
2. **Session controls.** `lab start 04` should create a unique Docker project, `lab verify 04` should report individual checks, `incident start INC-001` should reproduce the fault, and `hint` should reveal one clue. `exam start docker` should open a clean attempt, `progress` should report saved scores, `lab reset` should restore fixtures and `stop` should release only owned resources. Limit memory, processor use and elapsed time.
3. **Dashboard.** Use React, Vite and Tailwind for the frontend, FastAPI for the backend and SQLite for progress. Store attempts by learner, module and content version. Show a roadmap, resume button, daily challenge, lab and incident counts, quiz accuracy, exams, cheat sheets, experience points, achievements, settings and light and dark themes. Render existing Markdown and slides locally. Test with Pytest, Bats (Bash Automated Testing System) and Playwright.
4. **Isolation.** Bind to localhost. Allow only known lab actions. Keep the host shell and Docker socket inaccessible to the browser. Scope any xterm.js terminal or Monaco editor to a disposable workspace. Test that a session cannot reset another session.
5. **Content.** Share diagrams and animation controls in `animations/` using JavaScript, Mermaid and React Flow. Use `learning-paths/` for beginner, DevOps, reliability and platform tracks. Reuse module keys across tracks. Keep shared fixtures in `infrastructure/` and independent collections in `incidents/`, `exams/`, `capstones/`, `cheatsheets/` and `interview-preparation/`.
6. **Visual practice.** Cover processes, name lookup, handshakes, certificates, branches, image layers, container networks, pipelines, desired state, scheduling, load balancing, automatic scaling, Git drift, telemetry, replication and restore. Provide captions, play, pause, step, speed and reset. In the cluster simulation, increase traffic, stop a pod, observe traffic diversion, replacement and readiness, then deploy and roll back. Repeat on Kind.

### One evolving application

Start with the Task and Notes API and add persistent PostgreSQL storage in M13. Package it in M14 and route traffic through Nginx to the frontend and service in M15. Automate releases in M16–M17. Add a Valkey cache and RabbitMQ worker before moving to Kubernetes in M21. Instrument the services in M24–M27, secure and recover them in M28–M31, then operate the complete system in M32–M35.

### Incident practice

| Category | Target scenarios |
| --- | ---: |
| Linux | 15 |
| Networking and DNS | 15 |
| Git | 5 |
| Docker | 10 |
| Continuous integration and delivery | 10 |
| Infrastructure as Code | 10 |
| Kubernetes | 20 |
| Database | 10 |
| Observability | 10 |
| Security configuration | 5 |
| Disaster recovery | 5 |
| Combined production failures | 5 |
| **Total** | **120** |

Open the [incident practice guide](incidents/README.md). Start with INC-001, a 20-minute high-priority outage after a Compose deployment. Every request returns HTTP 502 Bad Gateway. Provide a lab terminal, logs, configuration, monitoring and deployment history. Ask learners to assess impact, gather evidence, restore service, verify records and write a cause and prevention note.

Score each incident out of 100 points. Award 20 for diagnosis, 30 for restoration, 15 for preserving data, 15 for verification, 10 for root cause and 10 for prevention. Automate observable checks and publish a rubric for written reasoning. Progress from a known fault with hints to an unknown fault, related failures, intermittent symptoms and a timed business scenario.

### Assessment and capstones

Weight the module score by conceptual quiz (10%), commands and configuration (15%), hands-on work (25%), troubleshooting (35%) and architecture or incident explanation (15%). The incident score contributes only to troubleshooting. Require at least 80% overall, every safety and data check, an independently solved incident and a passed practical exam. Offer unlimited retries and targeted revision.

For the deployment exam, check three ready replicas, working readiness probes, continuous availability under test traffic, rollback to the earlier version and intact records.

| Capstone | Deliverable | Acceptance test |
| --- | --- | --- |
| M15 Local release | Reproducible Compose stack | A fresh checkout serves requests and retains a task after restart |
| M19 Repeatable deployment | Pipeline and configuration inventory | A second run makes no changes and a bad release can be reversed |
| M23 Cluster delivery | Git-managed application | Replace a failed pod and correct drift under traffic |
| M31 Recovery rehearsal | Backup, monitoring evidence and recovery guide | Restore into a clean environment and reconcile all saved records |
| M35 Production simulation | Self-service deployment and incident report | Recover simultaneous failures under load and demonstrate a preventive change |

## Local and disconnected operation

Keep required accounts, paid subscriptions, external services and artificial intelligence keys at zero. Keep Codespaces, GitHub Actions, LocalStack and Ollama optional for learners. Explain where local tools model a cloud concept differently.

| Need | Local choice |
| --- | --- |
| Source hosting, builds and image distribution | Forgejo, local scripts or Jenkins, Distribution Registry |
| Compute, storage and provisioning | Local Linux virtual machines, SeaweedFS object storage, OpenTofu with local state |
| Clusters, routing and naming | Kind or k3d, Nginx or HAProxy, CoreDNS |
| Data, messaging and secrets | PostgreSQL, RabbitMQ, Valkey and OpenBao |
| Monitoring and paging | Prometheus, Grafana, Loki, Alloy, Tempo and Alertmanager with a local receiver |

- [ ] Connected setup downloads tools and images once. Verify that learning continues after disconnecting.
- [ ] Disconnected setup reads an `offline/` bundle with images, Python wheels, compiled frontend, documentation, animations, cluster dependencies, tools, quizzes, fixtures, version manifest and checksums. Verify checksums before installation. Test with no network, analytics or remote assets.
- [ ] Benchmark estimated memory tiers in gigabytes. Lite (4) covers reading, animations, Linux and Git. Standard (8) adds Docker. Advanced (16) adds selected cluster and monitoring labs. Full (32) runs integrated simulations. Start only the services in the selected lab.

## Release inventory

Count distinct tested items once, even when several paths reuse them. The Docker pilot counts toward these totals.

| Deliverable | Target |
| --- | ---: |
| Learning modules | 36 |
| Interactive animations | 100+ |
| Hands-on labs | 150+ |
| Production incidents | 120+ |
| Quiz questions | 1,000+ |
| Practical examinations | 36 |
| Capstone projects | 5 |
| Interview questions | 300+ |
| Cheat sheets | 36 |
| Mandatory cloud accounts | 0 |
| Mandatory paid subscriptions | 0 |
| Required artificial intelligence service keys | 0 |
| Software learning cost | $0 |
