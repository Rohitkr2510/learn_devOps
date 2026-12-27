"""PostgreSQL recovery exercises. No host ports, host data paths or persistent database volumes."""
import json
import secrets
import time
from pathlib import Path

from . import APP, POSTGRES, wait

DATA = "/var/lib/postgresql/data"
RAM = ["--tmpfs", DATA + ":size=256m,uid=70,gid=70,mode=0700"]


def sql(lab, role, statement, env=None):
    return lab.execute(role, "psql", "-XqAt", "-v", "ON_ERROR_STOP=1", "-U", "postgres", "-d", "tasks",
                       data=statement, env=env)


def database(lab, role):
    password = secrets.token_urlsafe(32)
    lab.launch(role, POSTGRES, network=lab.project, options=RAM,
               env={"POSTGRES_PASSWORD": secrets.token_urlsafe(32), "POSTGRES_DB": "tasks"})
    wait(lambda: lab.execute(role, "pg_isready", "-h", "127.0.0.1", "-U", "postgres", "-d", "tasks",
                             strict=False).returncode == 0, "PostgreSQL")
    sql(lab, role, """\\getenv pw PRACTICE_PASSWORD
CREATE ROLE learner LOGIN PASSWORD :'pw';
GRANT CREATE ON SCHEMA public TO learner;
""", {"PRACTICE_PASSWORD": password})
    return password


def backup(lab):
    archive = lab.execute("db", "pg_dump", "-Fc", "-U", "postgres", "tasks", binary=True)
    if not archive.startswith(b"PGDMP"):
        raise SystemExit("Backup did not complete.")
    Path("tasks.dump").write_bytes(archive)
    print("Backup bytes", len(archive), flush=True)


def restore(lab, role):
    lab.execute(role, "pg_restore", "--exit-on-error", "--single-transaction", "--no-owner", "--no-acl",
                "-U", "learner", "-d", "tasks", data=Path("tasks.dump").read_bytes(), binary=True)


def rows(lab, role):
    return json.loads(sql(lab, role, "SELECT json_agg(t ORDER BY id) FROM tasks t;"))


def replicate(lab, choice, check):
    lab.network()
    database(lab, "db")
    replica_password = secrets.token_urlsafe(32)
    sql(lab, "db", """\\getenv pw REPLICA_PASSWORD
CREATE ROLE standby LOGIN REPLICATION PASSWORD :'pw';
SET ROLE learner;
CREATE TABLE tasks(id SERIAL PRIMARY KEY, title TEXT NOT NULL);
INSERT INTO tasks(title) VALUES ('test backup'), ('test restore');
""", {"REPLICA_PASSWORD": replica_password})
    lab.execute("db", "sh", "-ec",
                """echo 'host replication standby all scram-sha-256' >> "$PGDATA/pg_hba.conf" """)
    sql(lab, "db", "SELECT pg_reload_conf();")
    lab.launch("replica", POSTGRES, "-ec",
               'pg_basebackup -h db -U standby -D "$PGDATA" -R -X stream -c fast && exec postgres',
               network=lab.project, options=[*RAM, "--user", "postgres", "--entrypoint", "sh"],
               env={"PGPASSWORD": replica_password})
    wait(lambda: sql(lab, "db", "SELECT count(*) FROM pg_stat_replication WHERE state='streaming';") == "1",
         "streaming replica")
    sql(lab, "db", "INSERT INTO tasks(title) VALUES ('confirm replication');")
    source = rows(lab, "db")
    wait(lambda: rows(lab, "replica") == source, "replicated rows")
    check(sql(lab, "replica", "SELECT pg_is_in_recovery();") == "t", "Expected a standby.")
    print("Streaming replica matched", len(source), "records", flush=True)
    backup(lab)
    check(choice != 1, "A streaming copy alone cannot demonstrate a point-in-time restore.")
    database(lab, "restored")
    restore(lab, "restored")
    if choice == 2:
        sql(lab, "restored", "UPDATE tasks SET title='incorrect' WHERE id=1;")
    check(rows(lab, "restored") == source, "A matching count can hide a changed title. Compare ordered records.")
    print("Fresh restore matched all rows", source)


def start_app(lab, password, image):
    lab.launch("api", image, network=lab.project, env={"TASK_STORE": "postgres", "PGPASSWORD": password})
    wait(lambda: lab.execute("api", "python", "-c",
         "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=2)",
         strict=False).returncode == 0, "task service")


def request(lab, title=None):
    program = """import json, sys, urllib.request
title = json.load(sys.stdin)
body = json.dumps({"title":title}).encode() if title else None
req = urllib.request.Request("http://127.0.0.1:8000/tasks", data=body, headers={"Content-Type":"application/json"})
with urllib.request.urlopen(req,timeout=5) as response:
    print(response.read().decode())
"""
    return json.loads(lab.execute("api", "python", "-c", program, data=json.dumps(title)))


def recover(lab, choice, check, image=APP):
    lab.network()
    original = database(lab, "db")
    start_app(lab, original, image)
    expected = [request(lab, title) for title in ("test backup", "test restore")]
    backup(lab)
    # Keep a single confirmed write outside the simulated failure domain.
    entry = request(lab, "after snapshot")
    Path("journal.json").write_text(json.dumps(entry))
    expected.append(entry)
    check(request(lab) == expected, "Check the healthy baseline before the outage.")
    print("Baseline confirmed", len(expected), "records", flush=True)
    started = time.monotonic()
    lab.remove("api")
    lab.remove("db")
    print("Practice service and its temporary database removed", flush=True)
    password = database(lab, "db")
    denied = lab.execute("db", "psql", "-h", "db", "-U", "learner", "-d", "tasks", "-c", "SELECT 1",
                         env={"PGPASSWORD": original}, strict=False)
    check(denied.returncode != 0 and "password authentication failed" in denied.stderr,
          "The replacement instance must reject the previous credential.")
    print("Previous application credential rejected")
    check(choice != 3, "A new empty service is missing the original records.")
    restore(lab, "db")
    start_app(lab, password, image)
    saved = request(lab)
    check(saved == expected[:-1], "The restored snapshot must match its original boundary.")
    print("Missing after snapshot restore", len(expected) - len(saved))
    if choice == 2:
        pending = json.loads(Path("journal.json").read_text())
        if pending["id"] not in {row["id"] for row in saved}:
            request(lab, pending["title"])
    actual = request(lab)
    elapsed = time.monotonic() - started
    lost = sum(row not in actual for row in expected)
    print(f"Recovery time {elapsed:.2f} seconds. Unrecovered records {lost}.")
    check(actual == expected, "Replay the acknowledged write after the snapshot and verify exact rows.")
    print("Reconciled all application records", actual)
    return dict(recovery_seconds=round(elapsed, 2), missing_after_restore=len(expected) - len(saved),
                unrecovered=lost, verified_rows=len(actual), previous_login_rejected=True)
