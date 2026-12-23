"""Main processes, tested through the HTTP API."""
from datetime import date, timedelta

import bcrypt

from conftest import USERS, make_project, make_task
from Repository import GetCertainTask, Login


class FakeDB:
    def __init__(self, rows): self.rows = rows
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def cursor(self): return self
    def execute(self, *a): pass
    def fetchall(self): return self.rows


def test_login_and_access(client, monkeypatch):
    from types import SimpleNamespace as NS
    hashed = bcrypt.hashpw(b"secret", bcrypt.gensalt()).decode()
    row = NS(Id=1, name="Admin", username="admin", password=hashed, permit="admin")
    monkeypatch.setattr(Login.pyodbc, "connect", lambda _: FakeDB([row]))
    r = client.request("GET", "/login", json={"username": "admin", "password": "secret"})
    assert r.status_code == 200
    assert client.get("/projects").status_code == 200


def test_create_user(as_user, repo):
    body = {"id": 9, "name": "n", "username": "new", "password": "p", "permit": "developer"}
    assert as_user(1).post("/users", json=body).status_code == 200
    assert repo.names() == ["insertUser"]


def test_create_project(as_user, repo):
    body = {"title": "p", "managerId": 1, "description": "d"}
    assert as_user(1).post("/projects", json=body).status_code == 200
    assert repo.names() == ["insertProject"]


def test_create_task(as_user, repo):
    body = {"title": "t", "projectId": 5, "description": "d", "priority": 3,
            "deadLine": str(date.today() + timedelta(days=1))}
    assert as_user(1).post("/tasks", json=body).status_code == 200
    assert repo.names() == ["insertTask"]


def test_developer_takes_task_and_updates_status(as_user, repo):
    client = as_user(2)
    assert client.put("/tasks/taskOwnerId", json={"taskId": 10, "taskOwnerId": 2}).status_code == 200
    assert client.put("/tasks/status", json={"taskId": 10, "status": "inTreatment"}).status_code == 200
    assert repo.names() == ["updateTaskOwnerId", "updateTaskStatus"]


def test_add_note(as_user, repo):
    body = {"taskId": 10, "context": "c", "userId": 2}
    assert as_user(2).post("/notes", json=body).status_code == 200
    assert repo.names() == ["insertNote"]


def test_admin_completes_task_and_project(as_user, repo, monkeypatch):
    client = as_user(1)
    assert client.put("/tasks/status", json={"taskId": 10, "status": "completed"}).status_code == 200
    monkeypatch.setattr(GetCertainTask, "getTasksByProjectId",
                        lambda i: [make_task(status="completed")])
    body = make_project(status="completed").model_dump(mode="json")
    assert client.put("/projects/status", json=body).status_code == 200
    assert repo.names() == ["updateTaskStatus", "updateProjectStatus"]
