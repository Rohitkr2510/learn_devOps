from __main__ import check, run, ROOT, LAB, PROJECT

from pathlib import Path
import os

run("bash", str(Path(__file__).with_name("rotate.sh")), str(choice))
os.chdir("rotation")
check(Path("run.log.1").read_text().strip() == "saved version one" and
      Path("run.log").read_text().strip() == "saved version two", "Check the previous and current logs.")
print("Rotated logs", Path("run.log.1").read_text(), Path("run.log").read_text())
print("Retained", sorted(Path(".").glob("backup.*")))
check(sorted(p.name for p in Path(".").glob("backup.*")) == ["backup.1", "backup.2"],
      "Keep the two most recent runs.")
run("cp", "backup.1", "restored")
check(Path("restored").read_text().strip() == "version one", "Restore the earlier copy.")
