"""Independent exams and reproducible local project evidence."""
import hashlib
import json
import random
import sqlite3
import subprocess
import uuid
from contextlib import closing

from scripts import incidents, lab_runner as runner

PROJECTS = {"M15": ["bash", "verify.sh", "2"],
            "M19": ["python3", "../../scripts/beginner.py", "--release"],
            "M23": ["bash", "verify.sh", "3"],
            "M31": ["./devops", "recovery-drill"],
            "M35": ["bash", "verify.sh", "1"]}


def capstone(key):
    meta = runner.catalog()[key]
    folder = runner.HOME / "evidence" / (key + "-" + uuid.uuid4().hex)
    folder.mkdir(mode=0o700, parents=True)
    cwd = runner.ROOT if key == "M31" else meta["folder"]
    env = runner.environment()
    env.pop("BASE_IMAGE", None)
    env["PROJECT"] = "learn-devops-" + uuid.uuid4().hex
    print("Running", key, "in", folder, flush=True)
    log = folder / "timeline.txt"
    with log.open("w") as output:
        try:
            runner.run(PROJECTS[key], cwd, env, max(900, meta["timeout_seconds"]), stdout=output,
                       stderr=subprocess.STDOUT)
        finally:
            print(log.read_text()[-1600:])
    print("[PASS] Capstone", key, log)


def main(args):
    if args.command == "capstone":
        for key in PROJECTS if args.project == "all" else [args.project]:
            capstone(key)
    else:
        exam(args)


TASKS = (runner.ROOT / "exams/tasks.txt").read_text(encoding="utf8").splitlines()
KEYS = [f"M{i:02}" for i in range(36)]


def paper(key, meta):
    if key not in KEYS:
        raise ValueError("Select M00 through M35")
    row = TASKS[KEYS.index(key)]
    number, prompt, answer, reason, distractor = row.split("|")
    incident = f"INC-{int(number):03}"
    quiz = json.loads((meta["folder"] / "quizzes/advanced.json").read_text(encoding="utf8"))[0]
    actions = {item["key"]: item["repair"] for item in incidents.settings(incident)}
    logs = [item["log"] for item in incidents.parts(incident)]
    questions = dict(concept=quiz["prompt"], configuration=prompt, practical=meta["challenge"],
                     diagnosis=incidents.CASES[incident]["impact"] + " · " + " / ".join(logs),
                     repair="Select the repairs to apply and verify",
                     explanation="Which explanation justifies the design?")
    options = dict(concept=quiz["choices"], practical=list(meta["options"]),
                   diagnosis=list(actions), repair=list(actions.values()), explanation=[reason, distractor])
    version = hashlib.sha256(json.dumps([row, quiz, questions, options, meta["frames"]]).encode()).hexdigest()[:16]
    rng = random.Random(version)
    expected = dict(concept=quiz["choices"][quiz["answer"]], configuration=answer, explanation=reason)
    for values in options.values():
        rng.shuffle(values)
    return dict(questions=questions, options=options, version=version), expected, incident, actions


def practical(key, choice):
    (runner.HOME / "sessions").mkdir(mode=0o700, parents=True, exist_ok=True)
    session = runner.Session("exam-" + uuid.uuid4().hex[:20], runner.catalog(), key)
    try:
        session.start()
        try:
            session.verify(str(choice))
        except subprocess.CalledProcessError:
            return False
        return True
    finally:
        session.stop()


def history():
    runner.HOME.mkdir(mode=0o700, parents=True, exist_ok=True)
    db = sqlite3.connect(runner.HOME / "learning.sqlite3", timeout=10)
    db.execute("""CREATE TABLE IF NOT EXISTS exams (
        id INTEGER PRIMARY KEY, module TEXT, version TEXT, score INTEGER,
        passed INTEGER, points TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP)""")
    return db


def progress():
    modules = runner.catalog()
    with closing(history()) as db:
        results = {}
        for key in KEYS:
            version = paper(key, modules[key])[0]["version"]
            count, best, passed = db.execute("""SELECT count(*),max(score),max(passed) FROM exams
                WHERE module=? AND version=?""", (key, version)).fetchone()
            results[key] = dict(attempts=count, best=best, passed=bool(passed))
        return results


def submit(key, version, answers):
    meta = runner.catalog()[key]
    form, expected, incident, actions = paper(key, meta)
    if version != form["version"]:
        raise ValueError("Exam changed. Start a fresh attempt.")
    for name, values in form["options"].items():
        value = answers.get(name)
        if name in ("diagnosis", "repair"):
            if not isinstance(value, list) or not all(v in values for v in value):
                raise ValueError("Select valid incident responses")
        elif value not in values:
            raise ValueError("Choose a valid " + name)
    repairs = [name for name, label in actions.items() if label in answers["repair"]]
    incident_result = incidents.grade(incident, answers["diagnosis"], repairs, True)
    solved = incident_result["score"] == 80 and set(repairs) == set(answers["diagnosis"])
    passed_lab = practical(key, meta["options"].index(answers["practical"]) + 1)
    points = {k: weight * (answers.get(k) == expected[k])
              for k, weight in (("concept", 10), ("configuration", 15), ("explanation", 15))}
    points.update(practical=25 * passed_lab, troubleshooting=35 * solved)
    score = sum(points.values())
    passed = score >= 80 and solved and passed_lab and incident_result["intact"]
    with closing(history()) as db, db:
        db.execute("INSERT INTO exams(module,version,score,passed,points) VALUES(?,?,?,?,?)",
                   (key, version, score, passed, json.dumps(points)))
    return dict(score=score, passed=passed, points=points,
                revise=[name for name, value in points.items() if not value])


def exam(args):
    if args.action == "progress":
        for key, result in progress().items():
            print(key, result)
        return
    key = args.module
    if key not in KEYS:
        raise ValueError("Choose M00 through M35")
    form = paper(key, runner.catalog()[key])[0]
    answers = {}
    for name, prompt in form["questions"].items():
        print(prompt)
        options = form["options"].get(name, [])
        for i, label in enumerate(options, 1):
            print(i, label)
        multi = name in ("diagnosis", "repair")
        try:
            value = input("Numbers separated by spaces > " if multi else "Answer > ").strip()
        except EOFError as exc:
            raise ValueError("Incomplete attempt. Restart the exam.") from exc
        if options:
            indexes = value.split()
            if not indexes or (not multi and len(indexes) != 1) or any(
                    n not in {str(i+1) for i in range(len(options))} for n in indexes):
                raise ValueError("Use the displayed option numbers")
            chosen = [options[int(n)-1] for n in indexes]
            answers[name] = chosen if multi else chosen[0]
        else:
            answers[name] = value
    result = submit(key, form["version"], answers)
    print(key, result)
    if not result["passed"]:
        raise ValueError("Review the listed sections and retry")
    print("[PASS] Independent exam", key)


if __name__ == "__main__":
    import sys

    payload = json.load(sys.stdin)
    try:
        print(json.dumps(submit(sys.argv[1], payload["version"], payload["answers"])))
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
