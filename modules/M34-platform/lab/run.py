import json
import re
import sys
from __main__ import LAB, ROOT, check

sys.path.insert(0, str(ROOT))
from scripts.platform_lab import deploy

try:
    spec = json.loads((LAB / "request.json").read_text(encoding="utf8"))
except (ValueError, OSError):
    check(False, "Restore a valid lab/request.json file.")
check(isinstance(spec, dict) and set(spec) == {"name", "task"}, "Supply only name and task.")
name, task = spec["name"], spec["task"]
check(isinstance(name, str) and re.fullmatch("[a-z][a-z0-9-]{0,23}", name) and name != "primary",
      "Choose a short lowercase name other than primary.")
check(isinstance(task, str) and 0 < len(task.strip()) <= 80, "Supply a short practice title.")
deploy(choice, check, name, task)
