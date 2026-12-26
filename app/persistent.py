"""Task creation and listing for the two durable storage labs."""
import os
import sqlite3
from contextlib import contextmanager

from fastapi import FastAPI

from app.main import TaskCreate, health

app = FastAPI()
app.get("/health")(health)
postgres = os.environ.get("TASK_STORE") == "postgres"


@contextmanager
def connection():
    if postgres:
        import psycopg

        db = psycopg.connect(host="db", user="learner", dbname="tasks", connect_timeout=4)
        identity = "SERIAL"
    else:
        db = sqlite3.connect(os.environ["TASK_DB"])
        identity = "INTEGER"
    try:
        with db:
            db.execute(f"CREATE TABLE IF NOT EXISTS tasks(id {identity} PRIMARY KEY, title TEXT NOT NULL)")
            yield db
    finally:
        db.close()


@app.post("/tasks", status_code=201)
def create(task: TaskCreate):
    with connection() as db:
        placeholder = "%s" if postgres else "?"
        key = db.execute(f"INSERT INTO tasks(title) VALUES ({placeholder}) RETURNING id",
                         (task.title,)).fetchone()[0]
        return dict(id=key, title=task.title, done=False)


@app.get("/tasks")
def tasks():
    with connection() as db:
        return [dict(id=i, title=t, done=False) for i, t in db.execute("SELECT * FROM tasks ORDER BY id")]
