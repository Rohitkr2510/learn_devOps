from __main__ import check, run, ROOT, LAB, PROJECT

import shutil
from pathlib import Path

rows = run("ps", "-A", "-o", "pid=,pcpu=,comm=").splitlines()
busy = max(rows, key=lambda row: float(row.split()[1]))
free = shutil.disk_usage(".").free
print("Free disk bytes", free)
print("Process count", len(rows))
check(choice == 2, "Which sample contains both headroom and a process number?")
print("Highest average processor share in this sample:", busy)
if Path("/proc/meminfo").exists():
    print(next(line for line in Path("/proc/meminfo").read_text().splitlines()
               if line.startswith("MemAvailable")))
else:
    print(run("vm_stat"))
