import pytest
from fastapi.testclient import TestClient

from app import database
from app.main import app


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Point SQLite at a new file before FastAPI starts and creates the table.
    monkeypatch.setattr(database, "DB_FILE", tmp_path / "test.db")
    with TestClient(app) as test_client:
        yield test_client


def test_delete_twice(client):
    created = client.post("/tasks", json={"title": "CRUD practice"})
    assert created.status_code == 201
    task_id = created.json()["id"]

    first = client.delete(f"/tasks/{task_id}")
    assert first.status_code == 204

    second = client.delete(f"/tasks/{task_id}")
    assert second.status_code == 404
    assert second.json()["detail"] == "Task not found"


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_tasks(client):
    created = client.post("/tasks", json={"title": "Learn Docker"})
    assert created.status_code == 201
    task = created.json()
    assert task["title"] == "Learn Docker"
    assert task["done"] is False

    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == [task]


def test_mark_task_done(client):
    created = client.post("/tasks", json={"title": "Run tests"})
    assert created.status_code == 201
    task_id = created.json()["id"]

    updated = client.patch(f"/tasks/{task_id}", json={"done": True})
    assert updated.status_code == 200
    assert updated.json()["done"] is True
    assert client.get("/tasks").json() == [
        {"id": task_id, "title": "Run tests", "done": True}
    ]


def test_delete_only_selected_task(client):
    keep = client.post("/tasks", json={"title": "Keep this task"})
    remove = client.post("/tasks", json={"title": "Remove this task"})
    assert keep.status_code == 201
    assert remove.status_code == 201
    task_id = remove.json()["id"]

    deleted = client.delete(f"/tasks/{task_id}")
    assert deleted.status_code == 204
    assert deleted.content == b""
    assert client.get("/tasks").json() == [keep.json()]


def test_reject_blank_title(client):
    response = client.post("/tasks", json={"title": "   "})
    assert response.status_code == 422
    assert client.get("/tasks").json() == []
