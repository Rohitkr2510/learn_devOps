from __main__ import check, run, ROOT, LAB, PROJECT

from pathlib import Path

run("git", "init", "-q")
for version in ("healthy", "broken"):
    Path("check.py").write_text(f"print('{version}')")
    run("git", "add", "check.py")
    run("git", "-c", "user.name=Lab", "-c", "user.email=lab@example.invalid", "commit", "-qm", version)
    run("python3", "-m", "py_compile", "check.py")
    print("Release probe", run("python3", "check.py"))
if choice == 2:
    run("git", "restore", "--source=HEAD~1", "check.py")
check(run("python3", "check.py") == "healthy", "Choose the revision that passed the probe.")
print("healthy")
