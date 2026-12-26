# Local setup for the four beginner labs

Use your own computer. You need internet access for the first downloads. The labs use local services. No cloud account, credit card or artificial intelligence key is required.

## Choose your terminal

Modules 01 and 02 use Bash, Git and standard shell tools including tar. Module 03 adds Python 3.12 or newer and curl. Module 04 adds Docker Engine and the Compose plugin. See [tested hardware and limits](P01-audit.md#hardware-baseline).

### Windows (Use WSL2 — Strongly Recommended)

DevOps runs on Linux. **WSL2** (Windows Subsystem for Linux) gives you a real Linux terminal right inside Windows.

1. Open **PowerShell as Administrator** and run:

   ```powershell
   wsl --install
   ```

2. Restart your computer when prompted and finish creating your Ubuntu username/password.
3. Open **Ubuntu** from the Start Menu and install starter tools:

   ```bash
   sudo apt update && sudo apt install -y git python3 python3-venv python3-pip curl jq shellcheck
   ```

4. Use Ubuntu for the rest of the guide. Clone into your Linux home folder to keep Linux and Windows Python environments separate. If Ubuntu already has a working Docker Engine, keep using it. Docker Desktop users can enable integration for Ubuntu in Settings → Resources.

### macOS

1. Install [Homebrew](https://brew.sh) if you do not have it.
2. Install starter tools:

   ```bash
   brew install git python@3.12 curl jq shellcheck
   export PATH="$(brew --prefix python@3.12)/libexec/bin:$PATH"
   ```

3. For Module 04+, install **Docker Desktop** (or **Colima** for a lightweight CLI-only option): `brew install --cask docker`.

### Linux (Ubuntu / Debian)

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip curl jq shellcheck
```

For Module 04, follow the Docker Engine installation instructions for [Ubuntu](https://docs.docker.com/engine/install/ubuntu/) or [Debian](https://docs.docker.com/engine/install/debian/). Include the Compose plugin. Start Docker before running the checks below.

---

## Verify Starter Setup

```bash
git --version
python3 --version
curl --version | head -n 1
```

### Expected Output (versions may be newer)

```text
git version 2.x.x
Python 3.12.x
curl 8.x.x ...
```

If Python reports a version below 3.12, install Python 3.12 or newer before Module 03. Keep your system Python in place.

## Get the course

In Bash, start in your home folder. If you already have a clone in this environment, open its top-level folder and skip cloning.

```bash
cd ~
git clone https://github.com/Rohitkr2510/learn_devOps.git
cd learn_devOps
ls modules
```

Expect four folders numbered 01 through 04. Stay in this folder for commands beginning with `modules/`.

```bash
bash modules/01-linux-and-shell/verify.sh
bash modules/01-linux-and-shell/cleanup.sh
```

Look for `All Module 01 checks passed!` and a count of removed archives. Continue with [the first lesson](../modules/01-linux-and-shell/README.md).

## Choose a workflow

For a visual course with progress tracking, follow the [learning dashboard guide](07-dashboard.md). It uses the same labs as the terminal runner.

Use [the local runner](06-local-runner.md) for disposable sessions. Its `./devops setup` command installs a separate Python environment for the runner. The steps below are for running the original lesson scripts directly.

## Before Module 03

Create a virtual environment, a private directory for the app’s Python packages. Run these commands from the repository root. If `app/.venv` belongs to another operating system, use a fresh clone.

```bash
python3 -m venv app/.venv
source app/.venv/bin/activate
python -m pip install -r app/requirements-dev.txt
python -m pytest -q app/tests
```

Expect `6 passed`. In a new terminal repeat the `source` command. If Python reports missing `ensurepip`, install the matching Python virtual environment package from the Ubuntu steps above.

## Before Module 04

```bash
docker info
docker compose version
bash modules/04-docker-and-containers/verify.sh
```

Expect a Docker server section, a Compose version and `All Module 04 checks passed! Verification stack removed.` The first build downloads images. If it fails, use [Docker troubleshooting](../modules/04-docker-and-containers/troubleshooting.md).
