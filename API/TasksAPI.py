from fastapi import APIRouter,Depends,Body
from Models import Task
from Service import TasksService
from DTOs.ModelIn.TaskIn import TaskIn
from API.Middlewares.Authority import autho


router = APIRouter()




#tasks
@router.get("/tasks")
def getAllTasks(currentUser=Depends(autho(3))):
    return TasksService.getAllTasks()


@router.get("/tasks/{id}")
def getTaskById(id:int,currentUser=Depends(autho(3))):
    return TasksService.getTaskById(id)


@router.post("/tasks")
def insertTask(task: TaskIn,currentUser=Depends(autho(1))):
    TasksService.insertTask(task)
    return {"message": "Task inserted successfully"}


@router.put("/tasks")
def updateTask(task: Task.Task,currentUser=Depends(autho(1))):
    TasksService.updateTask(task)
    return {"message": "Task updated successfully"}

@router.put("/tasks/status")
def updateTaskStatus(taskId:int=Body(...),status:str=Body(...),currentUser=Depends(autho(2))):
    TasksService.updateTaskStatus(taskId,status,currentUser)
    return {"message": "Task status updated successfully"}


@router.put("/tasks/taskOwnerId")
def updateTaskOwnerId(taskId:int=Body(...),taskOwnerId:int=Body(...),currentUser=Depends(autho(2))):
    TasksService.updateTaskOwnerId(taskId,taskOwnerId,currentUser)
    return {"message": "Task status updated successfully"}


@router.delete("/tasks")
def deleteTask(task: Task.Task,currentUser=Depends(autho(1))):
    TasksService.deleteTask(task)
    return {"message": "Task deleted successfully"}

@router.get("/tasks/TasksSorting/{p}/{kind}")
def getTasksSorting(p:str,kind:str,currentUser=Depends(autho(3))):
    return TasksService.getTasksSorting(p,kind)


@router.get("/tasks/ByDeadLine/{deadLine}")
def getTasksByDeadLine(deadLine:str,currentUser=Depends(autho(3))):
    return TasksService.getTasksByDeadLine(deadLine)


@router.get("/tasks/ByProjectId/{projectId}")
def getTasksByProjectId(projectId:int,currentUser=Depends(autho(3))):
    return TasksService.getTasksByProjectId(projectId)


@router.get("/tasks/ByTaskOwnerId/{ownerId}")
def getTasksByTaskOwnerId(ownerId:int,currentUser=Depends(autho(3))):
    return TasksService.getTasksByTaskOwnerId(ownerId)


@router.get("/tasks/ByPriority/{priority}")
def getTasksByPriority(priority:str,currentUser=Depends(autho(3))):
    return TasksService.getTasksByPriority(priority)


@router.get("/tasks/ByTitle/{title}")
def getTasksByTitle(title:str,currentUser=Depends(autho(3))):
    return TasksService.getTasksByTitle(title)


@router.get("/tasks/ByStatus/{status}")
def getTasksByStatus(status:str,currentUser=Depends(autho(3))):
    return TasksService.getTasksByStatus(status)