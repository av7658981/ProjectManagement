from Models.Task import Task
from environment import conn_str
from datetime import datetime
import pyodbc
from DTOs.ModelIn import TaskIn
from Models.MyError import NotFoundError
from Repository.DBErrorHandling import ErrorHandling


@ErrorHandling
def getAllTasks():
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks")
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    return tasks


@ErrorHandling
def getTaskById(id):
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks WHERE id = ?", (int(id),))
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    return tasks


@ErrorHandling
def insertTask(task:TaskIn.TaskIn):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO Tasks (title,projectId,taskOwnerId,description,status,priority,creationDate,deadLine) VALUES ( ?, ?, ?, ?, ?, ?, ?, ?)", (task.title,task.projectId,None,task.description,"open",task.priority,datetime.now(),task.deadLine))
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")


@ErrorHandling
def updateTask(task:Task):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Tasks set title=?, projectId=?, taskOwnerId=?, description=?, status=?, priority=?, creationDate=?, deadLine=? where id=?", (task.title, task.projectId, task.taskOwnerId, task.description, task.status, task.priority, task.creationDate, task.deadLine, task.id))
            if cursor.rowcount == 0:
                raise NotFoundError("Task not found")
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")


@ErrorHandling
def updateTaskStatus(taskId:int,status:str):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Tasks set status=? where id=?", (status, taskId))
            if cursor.rowcount == 0:
                raise NotFoundError("Task not found")
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")


@ErrorHandling
def updateTaskOwnerId(taskId:int,taskOwnerId):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Tasks set taskOwnerId=? where id=?", (taskOwnerId, taskId))
            if cursor.rowcount == 0:
                raise NotFoundError("Task not found")
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")


@ErrorHandling
def deleteTask(task:Task):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Delete from Tasks where id=?", (task.id,))
            if cursor.rowcount == 0:
                raise NotFoundError("Task not found")
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")






