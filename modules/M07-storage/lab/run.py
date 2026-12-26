from __main__ import check, run, ROOT, LAB, PROJECT

import os
import tarfile
from pathlib import Path

print("Host free file records", os.statvfs(".").f_favail)
files = [Path(str(i)) for i in range(100)]
for path in files:
    path.touch()
# Model the quota with a separate archive destination so the host disk stays safe.
if choice == 3:
    with tarfile.open("export.tar", "w") as archive:
        for path in files:
            archive.add(path)
    with tarfile.open("export.tar") as archive:
        check(set(archive.getnames()) == {p.name for p in files}, "Check the archive first.")
    for path in files:
        path.unlink()
print("Sample free records", sum(not p.exists() for p in files))
check(not any(p.exists() for p in files), "Free file records, then check available bytes.")
