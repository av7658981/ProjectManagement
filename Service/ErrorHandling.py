from datetime import date
from Models.MyError import DataError, NotFoundError
from Repository import Notes, Projects, Tasks, Users
TASK_STATUSES = ("open", "inTreatment", "awaiting", "returnedForRepair", "completed")


def require_user(user_id: int):
    user = Users.getUserById(user_id)
    if not user:
        raise NotFoundError(f"User {user_id} not found")
    return user


def require_project(project_id: int):
    found = Projects.getProjectById(project_id)
    if not found:
        raise NotFoundError(f"Project {project_id} not found")
    return found[0]


def require_task(task_id: int):
    found = Tasks.getTaskById(task_id)
    if not found:
        raise NotFoundError(f"Task {task_id} not found")
    return found[0]


def require_note(note_id: int):
    found = Notes.getNoteById(note_id)
    if not found:
        raise NotFoundError(f"Note {note_id} not found")
    return found[0]


def parse_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError:
        raise DataError(f"'{value}' is not a valid date, expected YYYY-MM-DD")


def parse_priority(value: str) -> int:
    try:
        number = int(value)
    except ValueError:
        raise DataError("Priority must be a number between 1 and 10")
    if not 1 <= number <= 10:
        raise DataError("Priority must be a number between 1 and 10")
    return number


def validate_status(status: str) -> str:
    if status not in TASK_STATUSES:
        raise DataError(f"Invalid status '{status}'. Allowed: {', '.join(TASK_STATUSES)}")
    return status
