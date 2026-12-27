"""Scan only the synthetic fixture in a disposable task image. Never mount the Docker socket."""
import json
from pathlib import Path
from . import APP, TRIVY, docker


def inventory(lab, choice, check):
    Path("rules.yaml").write_text("""rules:
  - id: training-marker
    category: practice
    title: Synthetic practice credential
    severity: HIGH
    regex: 'DEMO_ONLY_[A-Z]{12}'
""")
    Path("Dockerfile").write_text(f"FROM {APP}\nCOPY settings.txt /app/settings.txt\n")

    def build(value, tag):
        Path("settings.txt").write_text("practice_token=" + value + "\n")
        name = lab.project + ":" + tag
        docker("build", "--network=none", "--label", lab.label, "-q", "-t", name, ".")
        docker("save", "-o", "candidate.tar", name, timeout=180)

    def scan(*args):
        report = docker("run", "--pull=never", "--rm", "--label", lab.label, "--network=none",
                        "--cpus=1", "--memory=768m", "--pids-limit=128",
                        "-v", f"{Path.cwd()}:/practice:ro", TRIVY, "image", "--offline-scan",
                        "--skip-db-update", "--skip-java-db-update", "--disable-telemetry",
                        "--input", "/practice/candidate.tar", *args, timeout=180)
        return json.loads(report)

    def findings():
        report = scan("--scanners", "secret", "--secret-config", "/practice/rules.yaml", "--format", "json")
        return [item for result in report.get("Results", []) for item in result.get("Secrets", [])]

    build("DEMO_ONLY_" + "A" * 12, "fixture")
    check(any(f["RuleID"] == "training-marker" for f in findings()), "The positive control must be rejected.")
    print("Blocked synthetic secret", flush=True)
    check(choice != 1, "Keep the detection rule enabled.")
    if choice == 2:
        build("read-at-runtime", "repaired")
    check(not findings(), "Rebuild from the clean base without the marker.")
    bill = scan("--format", "cyclonedx")
    packages = [c for c in bill["components"] if c.get("type") == "library"]
    names = {c["name"].lower() for c in packages}
    check({"fastapi", "psycopg"} <= names, "Expected the application and database client in the inventory.")
    print("No secret findings. CycloneDX library count", len(packages))
    for item in packages:
        if item["name"].lower() in ("fastapi", "psycopg"):
            print(item["name"], item["version"])
    return bill
