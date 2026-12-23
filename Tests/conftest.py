"""Shared fixtures. No real database or environment.py is needed."""
import sys, types
from datetime import date, datetime, timedelta
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

# environment.py is git-ignored: always use a fake one, so tests never touch a real DB
env = types.ModuleType("environment")
env.conn_str = "fake"
env.SECRET_KEY = "test-secret-key-long-enough-for-hs256-signing"
env.ALGORITHM = "HS256"
env.NumberPermit = {"admin": 1, "developer": 2, "viewer": 3}
sys.modules["environment"] = env

import jwt
import pytest
from fastapi.testclient import TestClient

from Main import myServer
from Models.User import User
from Models.Task import Task
from Models.Project import Project
from Models.Note import Note
from Models.CurrenrUser import CurrentUser
from Repository import Users, Tasks, Projects, Notes, GetCertainTask, Report, Login

USERS = {
    1: User(id=1, name="Admin", username="admin", password="x", permit="admin"),
    2: User(id=2, name="Dev", username="dev", password="x", permit="developer"),
    3: User(id=3, name="View", username="view", password="x", permit="viewer"),
}


def make_task(**kw):
    data = dict(id=10, title="t", projectId=5, taskOwnerId=2, description="d", status="open",
                priority=3, creationDate=date.today(), deadLine=date.today() + timedelta(days=7))
    return Task(**{**data, **kw})


def make_project(**kw):
    data = dict(id=5, title="p", managerId=1, description="d", creationDate=date.today(), status="open")
    return Project(**{**data, **kw})


def make_note(**kw):
    data = dict(id=7, taskId=10, context="c", userId=2, creationDate=datetime.now())
    return Note(**{**data, **kw})


ADMIN = CurrentUser(id=1, permit="admin")
DEV = CurrentUser(id=2, permit="developer")


class Recorder:
    def __init__(self):
        self.calls = []

    def fn(self, name):
        return lambda *args: self.calls.append((name, args))

    def names(self):
        return [c[0] for c in self.calls]


@pytest.fixture(autouse=True)
def repo(monkeypatch):
    """Replace every repository call with an in-memory fake; record all writes."""
    rec = Recorder()
    writes = {
        Users: ["insertUser", "updateUser", "deleteUser"],
        Tasks: ["insertTask", "updateTask", "updateTaskStatus", "updateTaskOwnerId", "deleteTask"],
        Projects: ["insertProject", "updateProject", "updateProjectStatus", "deleteProject"],
        Notes: ["insertNote", "updateNote", "deleteNote"],
    }
    for module, names in writes.items():
        for name in names:
            monkeypatch.setattr(module, name, rec.fn(name))
    reads = [
        (Users, "getUserById", lambda i: USERS.get(i, [])),
        (Users, "getAllUsers", lambda: list(USERS.values())),
        (Users, "existUser", lambda n: any(u.username == n for u in USERS.values())),
        (Tasks, "getTaskById", lambda i: [make_task()] if i == 10 else []),
        (Tasks, "getAllTasks", lambda: [make_task()]),
        (Projects, "getProjectById", lambda i: [make_project()] if i == 5 else []),
        (Projects, "getAllProjects", lambda: [make_project()]),
        (Notes, "getNoteById", lambda i: [make_note()] if i == 7 else []),
        (Notes, "getAllNotes", lambda: [make_note()]),
        (GetCertainTask, "getTasksByProjectId", lambda i: []),
        (GetCertainTask, "getTasksByTaskOwnerId", lambda i: []),
        (Report, "getTasksSize", lambda: 1),
    ]
    for module, name, func in reads:
        monkeypatch.setattr(module, name, func)
    return rec


@pytest.fixture
def client():
    return TestClient(myServer, base_url="https://testserver", raise_server_exceptions=False)


@pytest.fixture
def as_user(client):
    def login_as(user_id):
        token = jwt.encode({"id": user_id, "permit": USERS[user_id].permit},
                           env.SECRET_KEY, algorithm=env.ALGORITHM)
        client.cookies.set("Authorization", token)
        return client
    return login_as
