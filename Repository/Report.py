from Models.Task import Task
from Models.User import User
from environment import conn_str
import pyodbc


def getTasksSize():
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
    return len(tasks)


def getTasksStatuse():
    status = {"open":0,"inTreatment":0,"awaiting":0,"returnedForRepair":0,"completed":0}
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Tasks")
            for row in cursor.fetchall():
                status[row.status]+=1
    cursor.close()
    conn.close()
    return status


def getTasksDeveloper():
    user={}
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Users")
            for row in cursor.fetchall():
                if row.permit == "developer":
                    user[row.Id]=0
            cursor.execute("SELECT * FROM Tasks")
            for row in cursor.fetchall():
                if type(row.taskOwnerId)==int:
                    user[row.taskOwnerId]+=1
    cursor.close()
    conn.close()
    return user

# def getTasksDeveloper():
#     with pyodbc.connect(conn_str) as conn:
#         with conn.cursor() as cursor:
#             cursor.execute("SELECT * FROM Tasks")
#             for row in cursor.fetchall():
#
#     cursor.close()
#     conn.close()
#     return user

