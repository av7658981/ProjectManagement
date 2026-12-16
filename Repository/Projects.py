from datetime import datetime

from Models.Project import Project
from environment import conn_str
import pyodbc

projects=[]
with pyodbc.connect(conn_str) as conn:
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM Projects")
        for row in cursor.fetchall():
            projects.append(Project(id=row.Id,title=row.title,managerId=row.managerId,description=row.description,creationDate=row.creationDate,status=row.status))
cursor.close()
conn.close()


def getAllProjects():
    projects = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Projects")
            for row in cursor.fetchall():
                projects.append(
                    Project(id=row.Id, title=row.title, managerId=row.managerId, description=row.description,
                            creationDate=row.creationDate, status=row.status))
    cursor.close()
    conn.close()
    return projects


def getProjectById(id):
    projects = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Projects WHERE id = ?", (int(id),))
            for row in cursor.fetchall():
                projects.append(
                    Project(id=row.Id, title=row.title, managerId=row.managerId, description=row.description,
                            creationDate=row.creationDate, status=row.status))
    cursor.close()
    conn.close()
    return projects
    # for i in projects:
    #     if i.id==id:
    #         return i
    # return None


def insertProject(project):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO Projects (title ,managerId ,description ,creationDate ,status) VALUES ( ?, ?, ?, ?, ?)", (project.title,project.managerId,project.description,datetime.now(),"open"))
            conn.commit()
            cursor.execute("SELECT * FROM Projects")
            # for row in cursor.fetchall():
            #     projects.append(Project(id=row.Id, title=row.title, managerId=row.managerId, description=row.description,creationDate=row.creationDate, status=row.status))
    cursor.close()
    conn.close()


def updateProject(project):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Projects set title=?, managerId=?, description=?, creationDate=?, status=? where id=?", (project.title, project.managerId, project.description, project.creationDate, project.status, project.id))
            conn.commit()
            cursor.execute("SELECT * FROM Projects")
            # for row in cursor.fetchall():
            #     projects.append(Project(id=row.Id, title=row.title, managerId=row.managerId, description=row.description,creationDate=row.creationDate, status=row.status))
    cursor.close()
    conn.close()


def updateProjectStatus(project):
    
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Projects set status=? where id=?", (project.status,project.id))
            conn.commit()
            cursor.execute("SELECT * FROM Projects")
            # for row in cursor.fetchall():
            #     projects.append(Project(id=row.Id, title=row.title, managerId=row.managerId, description=row.description,creationDate=row.creationDate, status=row.status))
    cursor.close()
    conn.close()


def deleteProject(project):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Delete from Projects where id=?", (project.id,))
            conn.commit()
            cursor.execute("SELECT * FROM Projects")
            # for row in cursor.fetchall():
            #     projects.append(Project(id=row.Id, title=row.title, managerId=row.managerId, description=row.description,creationDate=row.creationDate, status=row.status))
    cursor.close()
    conn.close()

