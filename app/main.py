import threading

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel

app = FastAPI(title="learn_devOps Task API")


class TaskCreate(BaseModel):
    title: str


# In-memory storage for now (resets when the server restarts — we will fix this later!)
# FastAPI runs `def` endpoints in a threadpool, so a lock prevents duplicate IDs under concurrency.
tasks_lock = threading.Lock()
tasks: list[dict[str, object]] = []
next_id = 1


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks() -> list[dict[str, object]]:
    with tasks_lock:
        return [dict(item) for item in tasks]


@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate) -> dict[str, object]:
    global next_id
    with tasks_lock:
        new_task: dict[str, object] = {
            "id": next_id,
            "title": task.title,
            "done": False,
        }
        next_id += 1
        tasks.append(new_task)
        return dict(new_task)


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int) -> Response:
    with tasks_lock:
        for idx, item in enumerate(tasks):
            if item["id"] == task_id:
                tasks.pop(idx)
                return Response(status_code=204)
    raise HTTPException(status_code=404, detail="Task not found")
