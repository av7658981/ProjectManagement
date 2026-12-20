from Models.CurrenrUser import CurrentUser
from datetime import date
from Models.MyError import AccessError, BusinessRuleError, DataError
from Repository import Tasks,GetCertainTask
from Models import Task
from  Mapper.TaskMapper import to_out,to_out_list
from DTOs.ModelIn import TaskIn
from Service.ErrorHandling import (require_task, require_project, require_user,
                            parse_date, parse_priority, validate_status)


def getAllTasks():
    return to_out_list(Tasks.getAllTasks())


def getTaskById(id:int):
    return to_out(require_task(id))


def insertTask(task: TaskIn.TaskIn):
    project = require_project(task.projectId)
    if project.status == "completed":
        raise BusinessRuleError("Cannot add tasks to a completed project")
    if task.deadLine < date.today():
        raise DataError("The deadline cannot be in the past")
    Tasks.insertTask(task)

def updateTask(task: Task.Task):
    require_task(task.id)
    require_project(task.projectId)
    if task.deadLine < task.creationDate:
        raise DataError("The deadline cannot be before the creation date")
    if task.taskOwnerId is not None:
        _require_developer(task.taskOwnerId)
    Tasks.updateTask(task)

def updateTaskStatus(taskId:int,status:str,currentUser:CurrentUser):
    validate_status(status)
    task = require_task(taskId)
    if currentUser.permit!="admin":
        if status in ("returnedForRepair", "completed"):
            raise AccessError("Only an admin can set this status")
        if task.taskOwnerId != currentUser.id:
            raise AccessError("Only the task owner can change its status")
        Tasks.updateTaskStatus(taskId, status)


def updateTaskOwnerId(taskId:int,taskOwnerId:int,currentUser:CurrentUser):
    if currentUser.permit!="admin":
        if currentUser.id!=taskOwnerId:
            raise AccessError("You can only assign a task to yourself")
    _require_developer(taskOwnerId)
    Tasks.updateTaskOwnerId(taskId,taskOwnerId)

def _require_developer(user_id: int):
    if require_user(user_id).permit != "developer":
        raise BusinessRuleError("A task can only be assigned to a developer")



def deleteTask(task: Task.Task):
    Tasks.deleteTask(task)

def getTasksSorting(p:str,kind:str):
    return  to_out_list(GetCertainTask.getTasksSorting(p,kind))


def getTasksByDeadLine(deadLine:str):
    return to_out_list(GetCertainTask.getTasksByDeadLine(parse_date(deadLine)))


def getTasksByProjectId(projectId:int):
    return  to_out_list(GetCertainTask.getTasksByProjectId(projectId))


def getTasksByTaskOwnerId(ownerId:int):
    return to_out_list(GetCertainTask.getTasksByTaskOwnerId(ownerId))


def getTasksByPriority(priority:str):
    return to_out_list(GetCertainTask.getTasksByPriority(parse_priority(priority)))


def getTasksByTitle(title:str):
    return to_out_list(GetCertainTask.getTasksByTitle(title))


def getTasksByStatus(status:str):
    return to_out_list(GetCertainTask.getTasksByStatus(validate_status(status)))
