from Repository import Tasks,GetCertainTask
from Models import Task
from  Mapper.TaskMapper import to_out,to_out_list
from DTOs.ModelIn import TaskIn


def getAllTasks():
    return to_out_list(Tasks.getAllTasks())


def getTaskById(id:int):
    return to_out(Tasks.getTaskById(id))


def insertTask(task: TaskIn.TaskIn):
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
    return  to_out_list(GetCertainTask.getTasksSorting(p,kind))


def getTasksByDeadLine(deadLine:str):
    return  to_out_list(GetCertainTask.getTasksByDeadLine(deadLine))


def getTasksByProjectId(projectId:int):
    return  to_out_list(GetCertainTask.getTasksByProjectId(projectId))


def getTasksByTaskOwnerId(ownerId:int):
    return to_out_list(GetCertainTask.getTasksByTaskOwnerId(ownerId))


def getTasksByPriority(priority:str):
    return to_out_list(GetCertainTask.getTasksByPriority(priority))


def getTasksByTitle(title:str):
    return to_out_list(GetCertainTask.getTasksByTitle(title))


def getTasksByStatus(status:str):
    return to_out_list(GetCertainTask.getTasksByStatus(status))