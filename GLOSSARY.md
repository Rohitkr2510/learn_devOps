# GLOSSARY.md

Every DevOps term and acronym used in this repo, explained in **one plain sentence**. Add any new acronym here the first time you use it in a module.

- **Argo CD (Argo Continuous Delivery):** A tool that keeps applications in Kubernetes aligned with the configuration saved in Git.
- **Bats (Bash Automated Testing System):** A tool for checking shell commands and scripts automatically.
- **npm:** The package manager used to install the dashboard’s JavaScript dependencies.
- **React:** A library that builds a browser interface from reusable components.
- **SQLite:** A database engine that saves structured data in a local file.
- **Vite:** A tool that builds the dashboard’s browser files from its source code.
- **GiB (Gibibyte):** A memory unit equal to 1,024 mebibytes.
- **MiB (Mebibyte):** A memory unit equal to 1,048,576 bytes.
- **HTML (HyperText Markup Language):** The language that structures a web page.
- **HTTPS (Hypertext Transfer Protocol Secure):** HTTP protected by an encrypted connection.
- **OOMKilled (Out of Memory Killed):** A process was stopped because available memory or its memory allowance ran out.
- **SLI (Service Level Indicator):** A measurement of service quality, such as the fraction of successful requests.
- **TCP (Transmission Control Protocol):** A way for two programs to exchange data reliably and in order.

- **.dockerignore:** A filter list telling Docker which files (`.venv`, `.git`, `.env`, tests) must never enter your container image or build context.
- **502 Bad Gateway:** An HTTP error meaning the front-door proxy/load balancer is working, but the backend app behind it is down or unreachable.
- **API (Application Programming Interface):** A structured menu of URLs that programs use to ask another program for data or actions.
- **Artifact:** A built output produced by a pipeline (like a container image, ZIP archive, or compiled binary).
- **ASGI (Asynchronous Server Gateway Interface):** The standard plug that connects modern Python web frameworks like FastAPI to servers like Uvicorn.
- **Bash:** The most widely used command-line shell on Linux, macOS, WSL2, and Git Bash for running commands and automation scripts.
- **Branch:** An isolated copy of your project's Git history where you can safely test changes without breaking `main`.
- **CI (Continuous Integration):** Automatically running tests and checks every time code is pushed or a pull request is opened.
- **CD (Continuous Delivery / Deployment):** Automatically packaging and shipping tested software to an environment.
- **chmod:** A Linux command that changes who is allowed to read, write, or execute (run) a file.
- **CLI (Command-Line Interface):** Typing text commands in a terminal instead of clicking buttons in a graphical window.
- **Codespaces:** A ready-to-use coding computer running inside your web browser, hosted by GitHub.
- **Container lifecycle:** The stages of creating, starting, pausing, stopping and removing a container.
- **Container:** A lightweight, portable box holding an app and everything it needs to run the same way on any machine.
- **Conventional Commits:** A simple commit-message format (`feat:`, `fix:`, `docs:`, `chore:`) that makes project history easy to scan and automate.
- **Cron:** A built-in timer that runs a script or workflow automatically on a schedule (for example, every Sunday at midnight).
- **CRLF / LF:** Two invisible ways files mark the end of a line — Windows uses CRLF (`\r\n`), while Linux/macOS/Docker use LF (`\n`).
- **CVE (Common Vulnerabilities and Exposures):** A public catalog ID number for a known security bug in software.
- **DevOps:** The practices and automation that help developers and operations work together to ship reliable software fast.
- **DevSecOps:** Building security checks directly into every step of coding, testing, and deployment instead of waiting until the end.
- **DNS (Domain Name System):** The internet's phonebook that translates a human name like `github.com` into a numeric IP address.
- **Docker:** The most popular tool for building, sharing, and running containers.
- **Docker Compose:** A tool that runs and connects multiple containers (like FastAPI + Nginx) together from one YAML file using private internal DNS.
- **Docker Engine / Daemon:** The background service that actually builds images and runs containers on your computer or server.
- **Dockerfile:** A short recipe file listing the steps to build a container image.
- **FastAPI:** A beginner-friendly Python framework for building clean web APIs with automatic documentation.
- **Git:** A tool that tracks every change made to files in a project, like an unlimited undo history with branches.
- **GitHub Actions:** GitHub's built-in automation runner that executes YAML workflow recipes when events happen in a repo.
- **git reflog:** Git's local safety log recording recent `HEAD` movements so you can recover commits after accidental resets.
- **git revert:** A safe undo command that adds a new commit canceling an earlier commit without rewriting shared history.
- **GitOps:** Managing live infrastructure and Kubernetes apps strictly through Git commits so Git is always the single source of truth.
- **Healthcheck:** A periodic mini-test (such as calling `/health`) letting Docker or Kubernetes tell if a running container is actually healthy.
- **grep / awk:** Built-in Linux text tools — `grep` searches for matching lines, and `awk` slices lines into columns to count or summarize data.
- **Helm:** A package manager for Kubernetes that bundles related YAML files into one reusable, customizable chart.
- **HTTP:** The request-and-response language web browsers and APIs use to talk over a network.
- **HTTP Header:** Extra metadata key/value lines sent alongside an HTTP request or response (like `Content-Type` or `X-Forwarded-By`).
- **HTTP Status Code:** A 3-digit number summarizing an HTTP result (e.g., `200` OK, `201` Created, `204` No Content, `404` Not Found, `422` Invalid Input).
- **IaC (Infrastructure as Code):** Defining servers, networks, and cloud resources in text files instead of clicking around in web consoles.
- **IAM (Identity and Access Management):** Rules controlling *who* (or *what service*) is allowed to do *which* action.
- **Image (Container Image):** A read-only snapshot built from a Dockerfile that you can launch into one or more running containers.
- **IP Address & Port:** A computer's street address (`127.0.0.1`) plus the specific apartment door number (`8000`, `8080`) where one app listens.
- **Ingress:** A Kubernetes traffic cop that routes external web requests to the right internal service.
- **JSON (JavaScript Object Notation) / YAML (YAML Ain’t Markup Language):** Human-readable text formats used to store settings, API payloads, and configuration files.
- **Kind (Kubernetes in Docker):** A free tool that runs a real local Kubernetes cluster inside Docker containers on your laptop.
- **Kubernetes (K8s):** A system that automatically runs, scales, restarts, and connects containers across one or many machines.
- **Lint / Linter:** An automated checker that spots formatting mistakes, typos, or bad habits in code and config files before you run them.
- **localhost / 127.0.0.1:** A special address that always means "this very computer," never going out to the public internet.
- **LocalStack:** A free local emulator that mimics AWS services inside Docker so you can practice cloud skills for \$0.
- **Merge Conflict:** When two Git branches edit the same lines differently, asking a human to choose which lines (`<<<<<<<`, `=======`, `>>>>>>>`) to keep.
- **Multi-stage Build:** A Dockerfile technique that installs/builds tools in a throwaway stage and copies only the clean result into a tiny final image.
- **Non-root User:** Running an app inside a container as a limited user (like `appuser`, never `root` / `uid=0`) to shrink blast radius if hacked.
- **Nginx:** A fast, battle-tested web server and reverse proxy commonly placed in front of backend APIs.
- **Log:** A timestamped diary of messages an app or server prints while running.
- **Metric:** A number measured over time (like CPU usage, error count, or request speed).
- **Observability:** Combining logs, metrics, and traces so you can figure out *why* a system broke without guessing.
- **PR (Pull Request):** A polite proposal to merge changes from one Git branch into another after review and automated checks.
- **Pydantic:** A Python library used by FastAPI that automatically checks incoming JSON data matches the expected shape and types.
- **pytest:** A popular Python testing tool that runs automated checks against your code and reports pass/fail results.
- **Race Condition:** A subtle bug where two tasks run at the same time and step on each other's shared data (for example, assigning duplicate IDs).
- **RBAC (Role-Based Access Control):** Granting permissions to roles (like "viewer" or "deployer") rather than individual people.
- **Reverse Proxy:** A front-door server (like Nginx) that receives incoming traffic and safely forwards it to backend apps.
- **SBOM (Software Bill of Materials):** An ingredient list showing every library and package inside a built app or container image.
- **Secret:** Sensitive data (passwords, API keys, tokens) that must **never** be committed to Git.
- **Shell:** A text-based program (such as Bash or PowerShell) that reads your typed commands and asks the operating system to run them.
- **SLO (Service Level Objective):** A clear reliability target, such as "99.9% of requests succeed each month."
- **SRE (Site Reliability Engineering):** Applying software engineering and automation to keep systems reliable, measurable, and calm during outages.
- **tar / gzip:** Linux tools that bundle multiple files into one archive (`tar`) and compress it smaller (`gzip`, creating `.tar.gz`).
- **Terraform:** A popular IaC tool that creates, updates, and destroys infrastructure cleanly from declarative files.
- **TLS (Transport Layer Security):** The encryption (the padlock in HTTPS) that keeps web traffic private in transit.
- **Uvicorn:** A lightweight Python ASGI web server that runs FastAPI apps.
- **venv (Virtual Environment):** An isolated folder holding a project's own Python packages so different projects never clash.
- **VPC (Virtual Private Cloud):** Your own isolated private network inside a cloud provider (or emulated locally).
- **XDG_STATE_HOME:** The desktop setting that tells a program where to store local state across runs.
- **WSL2 (Windows Subsystem for Linux):** A real Linux terminal built into Windows so Windows users can run native DevOps commands.
- **Inode** — A filesystem record containing details about a file.
- **Reflog** — The local Git reference log that remembers previous branch positions.
- **PostgreSQL** — A database server that stores records for applications.
- **WSL** — Windows Subsystem for Linux runs a Linux environment on Windows.
- **GET** — A web request method for reading a resource.
- **POST** — A web request method for submitting data.

## Delivery and automation terms

- **Continuous integration (CI)** checks a change before it joins a shared project.
- **Continuous delivery (CD)** keeps a tested application ready for release.
- **Rollback** restores an earlier working release.
- **Inventory** lists the machines to configure.
- **Idempotence** means repeating the same successful operation leaves the result unchanged.
- **OpenTofu** compares declared infrastructure with managed state and applies a plan.
- **Ansible** uses task lists called playbooks to configure machines.

## Cloud and Kubernetes terms

- **Object storage** keeps data under names called keys in collections called buckets.
- **Kind (Kubernetes in Docker)** runs a practice Kubernetes cluster in local containers.
- **Pod** is the Kubernetes unit that holds one or more containers running together.
- **Deployment** describes the intended application version and number of copies.
- **Service** directs network requests to pods that match its selection rules.
- **Persistent volume claim (PVC)** requests storage that can outlive a pod.
- **Helm chart** packages templates and settings for Kubernetes resources.
- **GitOps** uses a Git repository to record the intended state of a system.
- **Argo CD (Argo Continuous Delivery)** compares a deployment with that state and can correct differences.
- **Reconciliation** is the process of moving the current state toward the desired state.

## Observability and reliability terms

- **Telemetry** is data emitted by a running system, including measurements, logs and traces.
- **Scrape** means a monitoring tool reads measurements from a service.
- **Gauge** records a current value that can rise or fall. A counter accumulates events until reset.
- **Prometheus** collects time series and evaluates alert rules. **Grafana** displays signals together.
- **Alloy** forwards telemetry. **Loki** stores and searches log streams.
- **OpenTelemetry** provides common tools for collecting telemetry. **Tempo** stores and retrieves traces.
- **Trace** records one request across services. A **span** times a single operation within that request.
- **Site reliability engineering (SRE)** uses engineering practices to measure and improve service reliability.
- **Service level indicator (SLI)** is a measurement of service quality experienced by users.
- **Service level objective (SLO)** sets a target for an indicator over a specified window.
- **Error budget** counts how many bad events the objective permits within its window.

## Security and recovery terms

- **DevSecOps (development, security and operations)** integrates security checks into building and running software.
- **SBOM (software bill of materials)** lists software components in a package. CycloneDX is a format for exchanging that list.
- **Trivy** is the scanner used here to detect a training marker and inventory image components.
- **OpenBao** manages secrets and can issue and revoke practice certificates.
- **RBAC (role-based access control)** grants permissions according to a role.
- **Certificate rotation** replaces a certificate and retires its predecessor.
- **Replication** copies ongoing changes from a primary database to a standby.
- **Write journal** is a record of confirmed changes that can be replayed during recovery.
- **RTO (recovery time objective)** is the target time to restore service after a disruption.
- **RPO (recovery point objective)** is the maximum acceptable loss of recent history, expressed as time.

## Performance and resilience terms

- **p95** means the 95th percentile. At least 95 percent of observations are at or below this value.
- **ms** means milliseconds. One second contains 1,000 milliseconds.
- **Redelivery** means offering a job again when its earlier completion is uncertain.
- **Fault injection** deliberately introduces a controlled failure to observe recovery.

## Platform and deployment terms

- **Deployment template** means a repeatable recipe for starting a service with chosen settings.
- **Replica** means one running copy of a service.
- **Readiness gate** means a check that must pass before a service receives traffic.
- **Drain** means to stop sending new requests to a copy before changing it.
- **Capstone** means a project that combines skills from several lessons.
- **Kind (Kubernetes in Docker):** A tool that runs a real local Kubernetes cluster with each node as a Docker container, for $0 learning.
- **HPA (Horizontal Pod Autoscaler):** A controller that adds or removes pod replicas based on metrics such as CPU use.
- **IRSA (IAM Roles for Service Accounts):** On EKS, mapping a Kubernetes ServiceAccount to an AWS IAM role so pods get scoped AWS permissions.
- **Dataproc:** Google Cloud's managed Apache Spark/Hadoop service; separate from Kubernetes, with a Dataproc-on-GKE option.
