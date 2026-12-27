# M28 · Secure the task image

Development, security and operations (DevSecOps) brings security checks into everyday development. An image is the package used to start a container. A software bill of materials (SBOM) lists the components inside that package.

Think of a bill of materials as the ingredients list for a packaged meal. It helps you identify what was shipped. It cannot tell you that every ingredient is safe. This exercise uses Trivy for local secret detection and component inventory. The clean result applies to the configured secret checks only.

## Before you begin

Continue from M27. Use Bash from the repository root with Docker running. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). Linux and macOS users can use Bash directly. Run `./devops prepare-recovery` once while online. Look for `[PASS] Recovery tools ready`. Use only the supplied practice data.

## Predict the outcome

A practice image contains a fake credential. How should you prepare a release?

1. Disable the detection rule
2. Rebuild from a clean base without the marker and rescan
3. Publish the flagged image unchanged

Watch the [animated steps](slides.html). The commands in the illustrations describe the temporary lab. Use the launcher for the actual experiment.

## Read the evidence

The launcher builds and exports two disposable Docker images. The scanner sees only a read-only practice directory and runs without a network connection. The first scan is a positive control. If it fails to find the known marker, a clean second result would prove very little.

**Detect** · `Blocked synthetic secret`

A Trivy rule detects a deliberately fake marker in the practice settings. The scanner must reject that image first.

**Repair** · `COPY settings.txt /app/settings.txt`

Build a second image from the original clean base. The replacement file contains only an instruction to load the value at runtime.

**Inventory** · `CycloneDX library count`

Scan the repaired archive again and check that the inventory includes FastAPI and the PostgreSQL driver psycopg.

## Run the exercise

In the learning dashboard choose **Security and recovery**, open this module and start the lab. Select one response and verify. The terminal path uses a separate session.

```bash
./devops lab start M28
```

Expect three choices and a session path. Replace N with your chosen number.

```bash
./devops lab verify M28 --choice N
```

Read the evidence before the final `[PASS] Verified M28` or retry hint. Each attempt uses disposable resources. See [troubleshooting](troubleshooting.md) for help.

```bash
./devops lab stop M28
```

Expect the session to be removed. Docker keeps the prepared images.

## Independent investigation

Read `scripts/recovery/inventory.py`. Follow the path from the rejected settings file to the new image. Inspect `inventory.cdx.json` after the combined rehearsal. Search the components for fastapi and psycopg and record their versions.

## Take it further

Explain why deleting a sensitive file in a later image layer would be insufficient. For a real exposed credential, start by revoking or rotating it through your organization’s incident process.
