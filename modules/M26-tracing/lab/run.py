from __main__ import check, PROJECT

from scripts.observability import incident

report = incident(PROJECT)
operation = ["task.lookup", "task.encode", "refresh"][choice - 1]
before = report["before"]
check(operation == max(before, key=before.get), "Compare the sibling operation durations.")
saving = before[operation] - report["after"][operation]
print(f"{operation} improved by {saving:.2f} milliseconds")
check(saving > 0, "Repeat with the injected delay removed.")
