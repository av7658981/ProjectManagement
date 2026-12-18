from fastapi import APIRouter
from Models import Task
from Service import TasksService
from DTOs.ModelIn.TaskIn import TaskIn


router = APIRouter()




#tasks
@router.get("/tasks")
def getAllTasks():
    return TasksService.getAllTasks()


@router.get("/tasks/{id}")
def getTaskById(id:int):
    return TasksService.getTaskById(id)


@router.post("/tasks")
def insertTask(task: TaskIn):
    TasksService.insertTask(task)
    return {"message": "Task inserted successfully"}


@router.put("/tasks")
def updateTask(task: Task.Task):
    TasksService.updateTask(task)
    return {"message": "Task updated successfully"}

@router.put("/tasks/status")
def updateTaskStatus(task: Task.Task):
    TasksService.updateTaskStatus(task)
    return {"message": "Task status updated successfully"}


@router.put("/tasks/taskOnerId")
def updateTaskOnerId(task: Task.Task):
    TasksService.updateTaskOnerId(task)
    return {"message": "Task status updated successfully"}


@router.delete("/tasks")
def deleteTask(task: Task.Task):
    TasksService.deleteTask(task)
    return {"message": "Task deleted successfully"}

@router.get("/tasks/TasksSorting/{p}/{kind}")
def getTasksSorting(p:str,kind:str):
    return TasksService.getTasksSorting(p,kind)


@router.get("/tasks/{deadLine}")
def getTasksByDeadLine(deadLine:str):
    return TasksService.getTasksByDeadLine(deadLine)


@router.get("/tasks/{projectId}")
def getTasksByProjectId(projectId:int):
    return TasksService.getTasksByProjectId(projectId)


@router.get("/tasks/{ownerId}")
def getTasksByTaskOwnerId(ownerId:int):
    return TasksService.getTasksByTaskOwnerId(ownerId)


@router.get("/tasks/{priority}")
def getTasksByPriority(priority:str):
    return TasksService.getTasksByPriority(priority)


@router.get("/tasks/{title}")
def getTasksByTitle(title:str):
    return TasksService.getTasksByTitle(title)


@router.get("/tasks/{status}")
def getTasksByStatus(status:str):
    return TasksService.getTasksByStatus(status)