from Models.Task import Task
from environment import conn_str
from datetime import datetime
import pyodbc

tasks=[]
with pyodbc.connect(conn_str) as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM Tasks")
        for row in cursor.fetchall():
            tasks.append(Task(id=row.Id,title=row.title,projectId=row.projectId,taskOwnerId=row.taskOwnerId,description=row.description,status=row.status,priority=row.priority,creationDate=row.creationDate,deadLine=row.deadLine))
cursor.close()
conn.close()


def getAllTasks():
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks")
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks


def getTaskById(id):
    tasks = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks WHERE id = ?", (int(id),))
            for row in cursor.fetchall():
                tasks.append(Task(id=row.Id, title=row.title, projectId=row.projectId, taskOwnerId=row.taskOwnerId,
                                  description=row.description, status=row.status, priority=row.priority,
                                  creationDate=row.creationDate, deadLine=row.deadLine))
    cursor.close()
    conn.close()
    return tasks
    # for i in tasks:
    #     if i.id==id:
    #         return i
    # return None


def insertTask(task):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO Tasks (title,projectId,taskOwnerId,description,status,priority,creationDate,deadLine) VALUES ( ?, ?, ?, ?, ?, ?, ?, ?)", (task.title,task.projectId,None,task.description,"open",task.priority,datetime.now(),task.deadLine))
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")
            # for row in cursor.fetchall():
            #     tasks.append(Task(id=row.Id,title=row.title,projectId=row.projectId,taskOwnerId=row.taskOwnerId,description=row.description,status=row.status,priority=row.priority,creationDate=row.creationDate,deadLine=row.deadLine))
    cursor.close()
    conn.close()


def updateTask(task):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Tasks set title=?, projectId=?, taskOwnerId=?, description=?, status=?, priority=?, creationDate=?, deadLine=? where id=?", (task.title, task.projectId, task.taskOwnerId, task.description, task.status, task.priority, task.creationDate, task.deadLine, task.id))
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")
            # for row in cursor.fetchall():
            #     tasks.append(Task(id=row.Id,title=row.title,projectId=row.projectId,taskOwnerId=row.taskOwnerId,description=row.description,status=row.status,priority=row.priority,creationDate=row.creationDate,deadLine=row.deadLine))
    cursor.close()
    conn.close()

def updateTaskStatus(task):
    #שינוי סטטוס לסטטוס שניתן(הושלם והחזרה לתיקון –רק למנהל)
    if task.status!="open"  or task.status!="inTreatment" or task.status!="awaiting":
        print("צריך הרשאה")
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Tasks set status=? where id=?", (task.status, task.id))
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")
            # for row in cursor.fetchall():
            #     tasks.append(Task(id=row.Id,title=row.title,projectId=row.projectId,taskOwnerId=row.taskOwnerId,description=row.description,status=row.status,priority=row.priority,creationDate=row.creationDate,deadLine=row.deadLine))
    cursor.close()
    conn.close()


def updateTaskOnerId(task):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Tasks set taskOwnerId=? where id=?", (task.taskOwnerId, task.id))
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")
            # for row in cursor.fetchall():
            #     tasks.append(Task(id=row.Id,title=row.title,projectId=row.projectId,taskOwnerId=row.taskOwnerId,description=row.description,status=row.status,priority=row.priority,creationDate=row.creationDate,deadLine=row.deadLine))
    cursor.close()
    conn.close()


def deleteTask(task):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Delete from Tasks where id=?", (task.id,))
            conn.commit()
            cursor.execute("SELECT * FROM Tasks")
            # for row in cursor.fetchall():
            #     tasks.append(Task(id=row.Id,title=row.title,projectId=row.projectId,taskOwnerId=row.taskOwnerId,description=row.description,status=row.status,priority=row.priority,creationDate=row.creationDate,deadLine=row.deadLine))
    cursor.close()
    conn.close()






