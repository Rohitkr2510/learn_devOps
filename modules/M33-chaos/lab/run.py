import sqlite3
import subprocess
import sys
import time
from pathlib import Path
from __main__ import LAB, check

jobs = [(i, f"Task {i}") for i in range(1, 7)]
worker = [sys.executable, str(LAB / "worker.py")]
db = sqlite3.connect("jobs.db")
db.executescript("""
    CREATE TABLE jobs(id INTEGER PRIMARY KEY, title TEXT, done INTEGER DEFAULT 0);
    CREATE TABLE results(id INTEGER PRIMARY KEY, title TEXT);
""")
with db:
    db.executemany("INSERT INTO jobs(id,title) VALUES (?,?)", jobs)


def verify(count):
    saved = db.execute("SELECT * FROM results ORDER BY id").fetchall()
    pending = db.execute("SELECT id,title FROM jobs WHERE done=0 ORDER BY id").fetchall()
    print("Committed", len(saved), "| pending", len(pending))
    check(saved == jobs[:count] and pending == jobs[count:], "Compare each task and its receipt.")


dependency = Path("dependency")
dependency.touch()
with subprocess.Popen(worker + ["--pause"]) as process:
    try:
        for _ in range(500):
            if Path("writing").exists():
                break
            time.sleep(.01)
        check(Path("writing").exists() and process.poll() is None, "Worker missed interruption point.")
    finally:
        process.terminate()
        process.wait(timeout=5)
verify(1)
dependency.unlink()
check(subprocess.run(worker, timeout=10).returncode == 75, "Worker must defer without its dependency.")
verify(1)
dependency.touch()
subprocess.run(worker, check=True, timeout=10)
verify(6)
with db:
    db.execute("UPDATE jobs SET done=0")
subprocess.run(worker, check=True, timeout=10)
verify(6)
db.close()
check(choice == 3, "Check saved results after redelivery.")
