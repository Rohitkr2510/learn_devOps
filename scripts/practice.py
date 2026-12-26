"""Versioned question banks and assessment records for one local learner."""
import hashlib
import json
import subprocess
import threading
from http.client import HTTPException

from fastapi import HTTPException as Error
from pydantic import BaseModel, ConfigDict, Field, StrictInt, StrictStr

from scripts import pilot

DOCKER_SLOT = threading.BoundedSemaphore(1)
LEVELS = ("beginner", "intermediate", "advanced")
LIVE = ("lifecycle", "routing", "recovery", "exam")


class Submission(BaseModel):
    model_config = ConfigDict(extra="forbid")
    version: str = Field(max_length=32)
    choices: list[StrictInt | StrictStr] = Field(min_length=1, max_length=50)


def activities(key):
    return LEVELS + (("incidents", *LIVE) if key == "04" else ())


def load(folder, key, task):
    if task not in activities(key):
        raise Error(404, "Unknown activity")
    if task in LIVE:
        return pilot.image().split("-")[-1], []
    raw = (folder / "quizzes" / (task + ".json")).read_bytes()
    return hashlib.sha256(raw).hexdigest()[:16], json.loads(raw)


def summary(db, folder, key):
    totals = {}
    for task in activities(key):
        rev, questions = load(folder, key, task)
        stats = db.execute("""SELECT count(*) AS attempts, max(score) AS best,
                            max(passed) AS passed FROM assessments
                            WHERE module=? AND task=? AND version=?""", (key, task, rev)).fetchone()
        totals[task] = dict(stats, version=rev, size=len(questions))
    return totals


def assess(folder, key, task, data):
    rev, questions = load(folder, key, task)
    if rev != data.version:
        raise Error(409, "The activity changed. Reload before trying again.")
    answers = data.choices
    if task in LIVE:
        if not all(isinstance(value, str) for value in answers):
            raise Error(422, "Expected configuration choices")
        if not DOCKER_SLOT.acquire(blocking=False):
            raise Error(409, "Another Docker exercise is running. Retry when it finishes.")
        try:
            checks = pilot.run(task, answers)
        except ValueError as exc:
            raise Error(422, str(exc)) from exc
        except (RuntimeError, OSError, HTTPException, subprocess.SubprocessError) as exc:
            raise Error(503, f"Check Docker and run ./devops prepare-offline. {exc}") from exc
        finally:
            DOCKER_SLOT.release()
        review = [dict(correct=ok, explanation=detail) for ok, detail in checks]
    else:
        if len(answers) != len(questions) or any(
            type(value) is not int or not 0 <= value < len(q["choices"])
            for value, q in zip(answers, questions)
        ):
            raise Error(422, "Select one answer for every question")
        review = [dict(correct=value == q["answer"], prompt=q["prompt"],
                       selected=q["choices"][value], answer=q["choices"][q["answer"]],
                       explanation=q["explanation"]) for q, value in zip(questions, answers)]
    correct = sum(row["correct"] for row in review)
    total = len(review)
    passed = correct == total if task in LIVE else correct * 5 >= total * 4
    return dict(correct=correct, total=total, score=round(100 * correct / total), passed=passed,
                review=review)
