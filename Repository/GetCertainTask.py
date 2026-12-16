from Models.Task import Task
from environment import conn_str
import pyodbc

tasks=[]
with pyodbc.connect(conn_str) as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM Tasks")
        for row in cursor.fetchall():
            tasks.append(Task(id=row.Id,title=row.title,projectId=row.projectId,taskOwnerId=row.taskOwnerId,description=row.description,status=row.status,priority=row.priority,creationDate=row.creationDate,deadLine=row.deadLine))
cursor.close()
conn.close()


def getTasksByTitle(title):
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks WHERE title LIKE ?",(title +"%",))
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks


def getTasksByStatus(status):
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks WHERE status LIKE ?",(status +"%",))
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks


def getTasksByPriority(priority):
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks WHERE priority = ? ", (priority,))
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks


def getTasksByTaskOwnerId(taskOwnerId):
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks WHERE taskOwnerId = ?",(taskOwnerId,))
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks

def getTasksByProjectId(projectId):
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks WHERE projectId = ?",(projectId,))
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks

def getTasksByDeadLine(deadLine):
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks WHERE deadLine <= CAST(? AS DATE)",(deadLine,))
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks


def getTasksSorting(p,kind):
    if  kind!="ASC" and kind!="asc" and kind!="DESC" and kind!="desc":
        return []
    pr = {"id": "id","title": "title","deadline": "deadline","status": "status","projectId":"projectId","taskOwnerId":"taskOwnerId","description":"description","creationDate":"creationDate","priority":"priority"}
    if p not in pr:
        return []
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute(f"SELECT * FROM Tasks ORDER BY {p} {kind}")
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks