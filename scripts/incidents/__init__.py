"""Offline incident simulations. Every attempt starts with a private task store."""
import json
import sqlite3
import tempfile
import time
from contextlib import closing, contextmanager
from pathlib import Path

CASES = {row["id"]: row for path in sorted(Path(__file__).parent.glob("cases-*.json"))
         for row in json.loads(path.read_text(encoding="utf8"))}
TASKS = [(1, "Receive order"), (2, "Reserve inventory"), (3, "Send receipt")]


def parts(key):
    return [CASES[k] for k in CASES[key].get("parts", [key])]


def settings(key):
    active = parts(key)
    others = [row for row in CASES.values() if row["category"] == active[0]["category"]
              and row not in active]
    return sorted(active + others[:2], key=lambda row: row["key"])


def probe(path, rows):
    current = json.loads(path.read_text())
    failures = []
    logs = []
    for attempt in range(1, 7):
        errors = [r["log"] for r in rows if current[r["key"]] != r["healthy"]
                  and (not r.get("intermittent") or attempt % 3 == 0)]
        failures.append(bool(errors))
        logs.extend(errors)
    return dict(metrics=" ".join("FAIL" if f else "OK" for f in failures),
                failures=sum(failures), logs=list(dict.fromkeys(logs)))


@contextmanager
def fixture(key):
    rows = settings(key)
    baseline = {r["key"]: r["healthy"] for r in rows}
    with tempfile.TemporaryDirectory(prefix="incident-") as folder:
        path = Path(folder) / "config.json"
        path.write_text(json.dumps(baseline))
        with closing(sqlite3.connect(Path(folder) / "tasks.db")) as db:
            with db:
                db.execute("CREATE TABLE tasks(id INTEGER PRIMARY KEY,title TEXT)")
                db.executemany("INSERT INTO tasks VALUES (?,?)", TASKS)
            if probe(path, rows)["failures"]:
                raise ValueError("Baseline failed")
            changed = baseline | {r["key"]: r["broken"] for r in parts(key)}
            path.write_text(json.dumps(changed))
            evidence = probe(path, rows)
            if len(evidence["logs"]) != len(parts(key)):
                raise ValueError(f"Incomplete injection for {key}")
            yield path, db, dict(**evidence, config=changed, history=baseline,
                                 actions={r["key"]: r["repair"] for r in rows},
                                 hint=parts(key)[0]["key"] if key <= "INC-010" else None)


def grade(key, diagnosis, repairs, verify):
    with fixture(key) as (path, db, evidence):
        config = evidence["config"].copy()
        for name in repairs:
            config[name] = evidence["history"][name]
        path.write_text(json.dumps(config))
        result = probe(path, settings(key))
        intact = db.execute("SELECT * FROM tasks ORDER BY id").fetchall() == TASKS
        recovered = result["failures"] == 0
        correct = {r["key"] for r in parts(key)}
        points = dict(diagnosis=20 * (set(diagnosis) == correct), restoration=30 * recovered,
                      data=15 * intact, verification=15 * (verify and recovered and intact))
        return dict(**result, intact=intact, points=points, score=sum(points.values()),
                    before=evidence["metrics"])


class DrillInterrupt(KeyboardInterrupt):
    """Controlled interruption, separate from the operator pressing Ctrl+C."""


def replay(key, interrupt=False):
    if interrupt:
        try:
            with fixture(key) as (path, _, evidence):
                raise DrillInterrupt()
        except DrillInterrupt:
            if path.parent.exists():
                raise ValueError("Interrupted fixture still present")
        return evidence["metrics"]
    names = [r["key"] for r in parts(key)]
    result = grade(key, names, names, True)
    if result["score"] != 80:
        raise ValueError(f"Recovery failed for {key}")
    return result["before"] + " → " + result["metrics"]


def play(key):
    start = time.monotonic()
    print(CASES[key]["impact"], "| target 20 minutes")
    with fixture(key) as (_, _, evidence):
        while True:
            cmd = input("logs / metrics / config / history / actions / hint / respond > ").strip()
            if cmd == "respond":
                break
            if cmd in evidence:
                print(evidence[cmd] or "No hint for this case")
        def select(prompt):
            names = input(prompt + " (space-separated setting names) > ").split()
            if not set(names) <= evidence["config"].keys():
                raise ValueError("Use setting names from config")
            return names
        diagnosis = select("Diagnose")
        repairs = select("Restore from history")
        verify = input("Repeat probes and compare all saved tasks? [y/N] ") == "y"
    result = grade(key, diagnosis, repairs, verify)
    print(result, "| elapsed seconds", int(time.monotonic() - start))
    print("Debrief", input("Cause and impact > "), input("Prevention > "))
    print("Review the remaining 20 points with incidents/README.md")


def arguments(commands):
    actions = commands.add_parser("incident").add_subparsers(dest="operation", required=True)
    actions.add_parser("list")
    actions.add_parser("play").add_argument("case", choices=CASES)
    for name in ("replay", "live"):
        parser = actions.add_parser(name)
        parser.add_argument("case", choices=["INC-001"] if name == "live" else [*CASES, "all"])
        parser.add_argument("--interrupt", action="store_true")


def main(args):
    if args.operation == "list":
        for key, row in CASES.items():
            print(key, row["category"], row["impact"])
    elif args.operation == "play":
        play(args.case)
    elif args.operation == "live":
        from .live import exercise
        exercise(args.interrupt)
    else:
        keys = list(CASES) if args.case == "all" else [args.case]
        for key in keys:
            print(key, replay(key, args.interrupt))
        print("[PASS]", len(keys), "interruptions cleaned" if args.interrupt else "simulations recovered")
    return 0
