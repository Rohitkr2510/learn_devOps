# Option B: Local Setup (Windows WSL2, macOS, or Linux)

Prefer working on your own computer? Follow **only** the section for your operating system. All tools below are **free**.

## Core Tools Needed (Install Gradually)

You only need **Git** and **Python 3.12+** to start Modules 01–03. Add Docker in Module 04, and Kind/Terraform in Modules 06–08.

---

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

4. For Module 04+, install **Docker Desktop for Windows** and turn on **Settings → Resources → WSL Integration** for your Ubuntu distro.

> **Using Git Bash on Windows (when your prompt ends with `$`)?** Remember Bash treats `\` as an escape character and cannot run `.ps1` scripts. Use forward slashes and `source app/.venv/Scripts/activate` instead of `app\.venv\Scripts\Activate.ps1`.

### macOS

1. Install [Homebrew](https://brew.sh) if you do not have it.
2. Install starter tools:

   ```bash
   brew install git python@3.12 curl jq shellcheck
   ```

3. For Module 04+, install **Docker Desktop** (or **Colima** for a lightweight CLI-only option): `brew install --cask docker`.

### Linux (Ubuntu / Debian)

```bash
sudo apt update && sudo apt install -y git python3 python3-venv python3-pip curl jq shellcheck
```

For Module 04+, follow the official Docker Engine install guide for your distro, then add your user to the `docker` group so you do not need `sudo` on every command.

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

Need to check a tool for later modules (Docker, Kind, Helm, Terraform)? We list exact install steps inside each module right when you actually need them — no overwhelming Day 1 downloads!
