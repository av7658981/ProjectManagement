from Repository import Tasks,GetCertainTask
from Models import Task


def getAllTasks():
    return Tasks.getAllTasks()


def getTaskById(id:int):
    return Tasks.getTaskById(id)


def insertTask(task: Task.Task):
    Tasks.insertTask(task)

def updateTask(task: Task.Task):
    Tasks.updateTask(task)

def updateTaskStatus(task: Task.Task):
    Tasks.updateTaskStatus(task)


def updateTaskOnerId(task: Task.Task):
    Tasks.updateTaskOnerId(task)


def deleteTask(task: Task.Task):
    Tasks.deleteTask(task)

def getTasksSorting(p:str,kind:str):
    return GetCertainTask.getTasksSorting(p,kind)


def getTasksByDeadLine(deadLine:str):
    return GetCertainTask.getTasksByDeadLine(deadLine)


def getTasksByProjectId(projectId:str):
    return GetCertainTask.getTasksByProjectId(projectId)


def getTasksByTaskOwnerId(ownerId:str):
    return GetCertainTask.getTasksByTaskOwnerId(ownerId)


def getTasksByPriority(priority:str):
    return GetCertainTask.getTasksByPriority(priority)


def getTasksByTitle(title:str):
    return GetCertainTask.getTasksByTitle(title)


def getTasksByStatus(status:str):
    return GetCertainTask.getTasksByStatus(status)