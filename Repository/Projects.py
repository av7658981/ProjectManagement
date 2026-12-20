from datetime import datetime

from Models.Project import Project
from environment import conn_str
import pyodbc
from DTOs.ModelIn import ProjectIn
from Models.MyError import NotFoundError
from Repository.DBErrorHandling import ErrorHandling


@ErrorHandling
def getAllProjects():
    projects = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Projects")
            for row in cursor.fetchall():
                projects.append(
                    Project(id=row.Id, title=row.title, managerId=row.managerId, description=row.description,
                            creationDate=row.creationDate, status=row.status))
    return projects


@ErrorHandling
def getProjectById(id:int):
    projects = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Projects WHERE id = ?", (int(id),))
            for row in cursor.fetchall():
                projects.append(
                    Project(id=row.Id, title=row.title, managerId=row.managerId, description=row.description,
                            creationDate=row.creationDate, status=row.status))
    return projects


@ErrorHandling
def insertProject(project:ProjectIn.ProjectIn):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO Projects (title ,managerId ,description ,creationDate ,status) VALUES ( ?, ?, ?, ?, ?)", (project.title,project.managerId,project.description,datetime.now(),"open"))
            conn.commit()
            cursor.execute("SELECT * FROM Projects")


@ErrorHandling
def updateProject(project:Project):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Projects set title=?, managerId=?, description=?, creationDate=?, status=? where id=?", (project.title, project.managerId, project.description, project.creationDate, project.status, project.id))
            if cursor.rowcount == 0:
                raise NotFoundError("Project not found")
            conn.commit()
            cursor.execute("SELECT * FROM Projects")


@ErrorHandling
def updateProjectStatus(project:Project):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Projects set status=? where id=?", (project.status,project.id))
            if cursor.rowcount == 0:
                raise NotFoundError("Project not found")
            conn.commit()
            cursor.execute("SELECT * FROM Projects")


@ErrorHandling
def deleteProject(project:Project):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Delete from Projects where id=?", (project.id,))
            if cursor.rowcount == 0:
                raise NotFoundError("Project not found")
            conn.commit()
            cursor.execute("SELECT * FROM Projects")


