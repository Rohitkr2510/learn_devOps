"""Disposable queue consumer. Result and acknowledgement share a transaction."""
import sqlite3
import sys
import time
from pathlib import Path

db = sqlite3.connect("jobs.db")
if not Path("dependency").exists():
    sys.exit(75)
for number, title in db.execute("SELECT id,title FROM jobs WHERE done=0 ORDER BY id").fetchall():
    with db:
        db.execute("INSERT INTO results VALUES (?,?) ON CONFLICT(id) DO NOTHING", (number, title))
        if number == 2 and "--pause" in sys.argv:
            Path("writing").touch()
            time.sleep(30)
        db.execute("UPDATE jobs SET done=1 WHERE id=?", (number,))
db.close()
