import pytest
from fastapi.testclient import TestClient

import app.main as main_module

client = TestClient(main_module.app)


@pytest.fixture(autouse=True)
def reset_state() -> None:
    """Clear in-memory tasks before every test so tests never affect each other."""
    main_module.tasks.clear()
    main_module.next_id = 1


def test_health_returns_ok() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_tasks() -> None:
    create_response = client.post("/tasks", json={"title": "Learn Docker"})
    assert create_response.status_code == 201
    assert create_response.json() == {
        "id": 1,
        "title": "Learn Docker",
        "done": False,
    }

    list_response = client.get("/tasks")
    assert list_response.status_code == 200
    assert list_response.json() == [
        {"id": 1, "title": "Learn Docker", "done": False}
    ]


def test_delete_task_and_do_not_reuse_id() -> None:
    first = client.post("/tasks", json={"title": "First"})
    assert first.status_code == 201
    assert first.json()["id"] == 1

    delete_response = client.delete("/tasks/1")
    assert delete_response.status_code == 204
    assert client.get("/tasks").json() == []

    second = client.post("/tasks", json={"title": "Second"})
    assert second.status_code == 201
    assert second.json()["id"] == 2


def test_delete_missing_task_returns_404() -> None:
    response = client.delete("/tasks/99")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}


def test_create_task_requires_title() -> None:
    response = client.post("/tasks", json={})
    assert response.status_code == 422
