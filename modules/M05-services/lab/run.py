from __main__ import check, run, ROOT, LAB, PROJECT

from pathlib import Path

journal = Path("journal")
for attempt in (1, 2):
    result = run("bash", "-c", "test -d tasks && echo ready || { echo missing task directory; exit 1; }", ok=False)
    with journal.open("a") as log:
        log.write(result.stdout)
    if attempt == 1:
        print(journal.read_text())
        if choice == 1:
            Path("tasks").mkdir()
        elif choice == 2:
            journal.unlink()
print(journal.read_text())
check(result.returncode == 0, "Repair the dependency named in the journal.")
