"""Loopback-only learning service. Lab commands run through the P02 launcher."""
from functools import lru_cache
import hashlib
import json
import re
import sqlite3
import subprocess
import sys
import uuid
from contextlib import contextmanager
from typing import Literal

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from scripts import lab_runner as runner, practice, incidents, assessment

ROOT = runner.ROOT
UI = ROOT / "platform/frontend/dist"
FILES = ("README.md", "slides.html", "troubleshooting.md", "verify.sh", "cleanup.sh",
         "lab/docker-compose.yml", "lab/nginx.conf", "lab/Dockerfile", "lab/git_practice.sh")
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)


@app.middleware("http")
async def local_only(request: Request, call_next):
    host = request.headers.get("host", "")
    if not re.fullmatch(r"(127\.0\.0\.1|localhost)(:[0-9]+)?", host):
        return JSONResponse({"detail": "Use localhost"}, status_code=403)
    if request.method not in ("GET", "HEAD") and (
        request.headers.get("origin") != f"http://{host}"
        or request.headers.get("x-devops-dashboard") != "1"
    ):
        return JSONResponse({"detail": "Use the local dashboard"}, status_code=403)
    response = await call_next(request)
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["Cache-Control"] = "no-store"
    return response


@contextmanager
def database():
    runner.HOME.mkdir(mode=0o700, exist_ok=True, parents=True)
    db = sqlite3.connect(runner.HOME / "learning.sqlite3", timeout=10)
    db.row_factory = sqlite3.Row
    try:
        with db:
            db.executescript("""
            CREATE TABLE IF NOT EXISTS profile (
                id INTEGER PRIMARY KEY, prefix TEXT NOT NULL, theme TEXT DEFAULT 'light',
                last_module TEXT);
            CREATE TABLE IF NOT EXISTS progress (
                module TEXT, version TEXT, tab TEXT DEFAULT 'lesson', section INTEGER DEFAULT 0,
                slide INTEGER DEFAULT 0, studied INTEGER DEFAULT 0, verified INTEGER DEFAULT 0,
                PRIMARY KEY(module, version));
            CREATE TABLE IF NOT EXISTS assessments (
                id INTEGER PRIMARY KEY, module TEXT, task TEXT, version TEXT,
                score INTEGER, passed INTEGER, result TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP);
            CREATE INDEX IF NOT EXISTS by_activity ON assessments(module,task,version);
            CREATE TABLE IF NOT EXISTS attempts (
                id INTEGER PRIMARY KEY, module TEXT, version TEXT, action TEXT,
                passed INTEGER, output TEXT, created TEXT DEFAULT CURRENT_TIMESTAMP);
            """)
            db.execute("INSERT OR IGNORE INTO profile(id,prefix) VALUES(1,?)",
                       ("web-" + uuid.uuid4().hex[:16],))
            # Release the profile initialization write lock before reading lesson files.
            db.commit()
            yield db
    finally:
        db.close()


def lesson(key):
    item = runner.catalog().get(key)
    if not item:
        raise HTTPException(404, "Unknown lesson")
    return item["folder"]


def version(folder):
    # Avoid rereading all 40 lessons on every progress update across a WSL mount.
    stamps = []
    for filename in (*FILES, "module.yaml"):
        path = folder / filename
        try:
            stat = path.stat()
        except FileNotFoundError:
            continue
        stamps.append((path, stat.st_mtime_ns, stat.st_size, stat.st_ino))
    return content_digest(tuple(stamps))


@lru_cache(maxsize=128)
def content_digest(stamps):
    digest = hashlib.sha256()
    for path, *_ in stamps:
        digest.update(path.read_bytes())
    return digest.hexdigest()[:16]


def workspace(db, key):
    return db.execute("SELECT prefix FROM profile").fetchone()[0] + "-" + key.lower()


def active(db, key):
    path = runner.HOME / "sessions" / workspace(db, key)
    return (path / ".session.json").is_file()


@app.get("/api/course")
def course():
    with database() as db:
        profile = db.execute("SELECT theme,last_module FROM profile").fetchone()
        modules = []
        for key, item in runner.catalog().items():
            rev = version(item["folder"])
            row = db.execute("SELECT * FROM progress WHERE module=? AND version=?", (key, rev)).fetchone()
            latest = db.execute("SELECT * FROM attempts WHERE module=? AND version=? ORDER BY id DESC LIMIT 1",
                                (key, rev)).fetchone()
            modules.append(dict(id=key, title=item["title"], active=active(db, key),
                                **{k: item[k] for k in ("challenge", "options", "frames", "level") if k in item},
                                practice=practice.summary(db, item["folder"], key),
                                progress=dict(row) if row else {}, latest=dict(latest) if latest else None))
        return dict(**profile, modules=modules)


@app.get("/api/activity")
def activity():
    with database() as db:
        return [dict(r) for r in db.execute("SELECT * FROM attempts ORDER BY id DESC LIMIT 50")]


@app.get("/api/content/{key}")
def content(key: str):
    folder = lesson(key)
    files = {name: (folder / name).read_text(encoding="utf-8")
             for name in FILES if (folder / name).is_file()}
    files["../../.dockerignore"] = (ROOT / ".dockerignore").read_text(encoding="utf-8")
    files["../../00-start-here/03-setup-local.md"] = (
        ROOT / "00-start-here/03-setup-local.md").read_text(encoding="utf-8")
    return files


class Position(BaseModel):
    tab: Literal["lesson", "slides", "lab", "help", "quiz", "simulation", "pilot"]
    section: int = Field(default=0, ge=0, le=200)
    slide: int = Field(default=0, ge=0, le=1000)
    studied: bool = False


@app.post("/api/position/{key}")
def position(key: str, data: Position):
    if data.tab == "pilot" and key != "04":
        raise HTTPException(404, "Pilot available in Module 04")
    rev = version(lesson(key))
    with database() as db:
        db.execute("UPDATE profile SET last_module=?", (key,))
        db.execute("""INSERT INTO progress(module,version,tab,section,slide,studied)
                      VALUES(?,?,?,?,?,?) ON CONFLICT(module,version) DO UPDATE SET
                      tab=excluded.tab,section=excluded.section,slide=excluded.slide,
                      studied=max(studied,excluded.studied)""",
                   (key, rev, data.tab, data.section, data.slide, data.studied))
    return {"saved": True}


@app.post("/api/theme/{theme}")
def theme(theme: Literal["light", "dark"]):
    with database() as db:
        db.execute("UPDATE profile SET theme=?", (theme,))
    return {"theme": theme}


@app.post("/api/lab/{key}/{action}")
def lab(key: str, action: Literal["start", "verify", "reset", "stop"],
        choice: Literal["1", "2", "3"] | None = None):
    rev = version(lesson(key))
    with database() as db:
        name = workspace(db, key)
        if active(db, key) == (action == "start"):
            raise HTTPException(409, "Session changed. Refresh the page and try again.")
    # No shell, user-defined commands, paths or session names cross this boundary.
    result = subprocess.run(
        [sys.executable, str(ROOT / "devops"), "--session", name, "lab", action, key,
         *(["--choice", choice] if choice and action == "verify" else [])],
        cwd=ROOT, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, errors="replace",
    )
    passed = result.returncode == 0
    output = re.sub(r"\x1b\[[0-9;]*m", "", result.stdout)[-16000:]
    with database() as db:
        db.execute("INSERT INTO attempts(module,version,action,passed,output) VALUES(?,?,?,?,?)",
                   (key, rev, action, passed, output))
        if passed and action == "verify":
            db.execute("""INSERT INTO progress(module,version,verified) VALUES(?,?,1)
                          ON CONFLICT(module,version) DO UPDATE SET verified=1""", (key, rev))
    return {"output": output, "passed": passed}


@app.get("/api/practice/{key}/{task}")
def questions(key: str, task: str):
    rev, bank = practice.load(lesson(key), key, task)
    with database() as db:
        rows = db.execute("""SELECT result, created FROM assessments WHERE module=? AND task=?
                           AND version=? ORDER BY id DESC LIMIT 10""", (key, task, rev))
        history = [dict(json.loads(r["result"]), created=r["created"]) for r in rows]
    return dict(version=rev, history=history, questions=[
        {k: v for k, v in q.items() if k not in ("answer", "explanation")} for q in bank
    ])


@app.post("/api/practice/{key}/{task}")
def grade(key: str, task: str, data: practice.Submission):
    result = practice.assess(lesson(key), key, task, data)
    with database() as db:
        db.execute("""INSERT INTO assessments(module,task,version,score,passed,result)
                      VALUES(?,?,?,?,?,?)""", (key, task, data.version, result["score"],
                                               result["passed"], json.dumps(result)))
    return result


@app.get("/api/exams")
def exam_progress():
    return assessment.progress()


@app.get("/api/exams/{key}")
def exam_form(key: str):
    if key not in assessment.KEYS:
        raise HTTPException(404, "Unknown exam")
    return assessment.paper(key, runner.catalog()[key])[0]


class ExamSubmission(BaseModel):
    version: str = Field(max_length=16)
    answers: dict[str, str | list[str]] = Field(max_length=6)


@app.post("/api/exams/{key}")
def score_exam(key: str, data: ExamSubmission):
    if key not in assessment.KEYS:
        raise HTTPException(404, "Unknown exam")
    # Run resource-limited labs outside the multithreaded web server.
    result = subprocess.run([sys.executable, "-m", "scripts.assessment", key],
                            input=data.model_dump_json(), text=True, cwd=ROOT,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if result.returncode:
        raise HTTPException(422, result.stdout[-500:])
    return json.loads(result.stdout.splitlines()[-1])


class IncidentAttempt(BaseModel):
    diagnosis: list[str] = Field(max_length=6)
    repairs: list[str] = Field(max_length=6)
    verify: bool
    cause: str = Field(max_length=500)
    prevention: str = Field(max_length=500)


@app.get("/api/incidents")
def library():
    return [dict(id=k, category=v["category"], impact=v["impact"]) for k, v in incidents.CASES.items()]


@app.get("/api/incidents/{key}")
def incident(key: str):
    if key not in incidents.CASES:
        raise HTTPException(404, "Unknown incident")
    with incidents.fixture(key) as (_, _, evidence), database() as db:
        last = db.execute("""SELECT result FROM assessments WHERE module='M33'
                           AND task=? ORDER BY id DESC LIMIT 1""", (key,)).fetchone()
        return dict(**evidence, previous=json.loads(last[0]) if last else None)


@app.post("/api/incidents/{key}")
def respond(key: str, data: IncidentAttempt):
    if key not in incidents.CASES:
        raise HTTPException(404, "Unknown incident")
    if not set(data.diagnosis + data.repairs) <= {row["key"] for row in incidents.settings(key)}:
        raise HTTPException(422, "Use settings from this exercise")
    result = incidents.grade(key, data.diagnosis, data.repairs, data.verify)
    result.update(cause=data.cause, prevention=data.prevention)
    with database() as db:
        db.execute("""INSERT INTO assessments(module,task,version,score,passed,result)
                      VALUES('M33',?,'1',?,?,?)""", (key, result["score"], result["score"] == 80,
                                                    json.dumps(result)))
    return result


# Imported by API tests without building the frontend.
app.mount("/", StaticFiles(directory=UI, html=True, check_dir=False), name="dashboard")
