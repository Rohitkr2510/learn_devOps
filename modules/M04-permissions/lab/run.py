from __main__ import check, run, ROOT, LAB, PROJECT

from pathlib import Path

task = Path("task")
task.write_text("private")
task.chmod(0)
task.chmod([0o644, 0o400, 0o600][choice - 1])
mode = task.stat().st_mode & 0o777
print("Mode", oct(mode))
check(mode == 0o600 and task.read_text() == "private", "Check owner write and public read bits.")
