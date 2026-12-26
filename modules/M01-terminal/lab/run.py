from __main__ import check, run, ROOT, LAB, PROJECT

from pathlib import Path
import shutil

source = Path("incoming/task.txt")
target = Path("app/task.txt")
source.parent.mkdir()
target.parent.mkdir()
source.write_text("ship lesson")
if choice == 1:
    shutil.copyfile(source, target)
elif choice == 2:
    target.touch()
else:
    source.rename(target)
print("Recovered:", target.read_text(), "Source remains:", source.exists())
check(target.read_text() == "ship lesson" and not source.exists(), "Check both paths and the text.")
