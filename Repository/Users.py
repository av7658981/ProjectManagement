from Models.User import User
from environment import conn_str
import pyodbc
from DTOs.ModelIn.UserIn import UserIn
from Models.MyError import NotFoundError
from Repository.DBErrorHandling import ErrorHandling


@ErrorHandling
def getAllUsers():
    users = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Users")
            for row in cursor.fetchall():
                users.append(
                    User(id=row.Id, name=row.name, username=row.username, password=row.password, permit=row.permit))
    return users


@ErrorHandling
def getUserById(id:int):
    user=[]
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Users WHERE id = ?", (int(id),))
            for row in cursor.fetchall():
                user=(User(id=row.Id, name=row.name, username=row.username, password=row.password, permit=row.permit))
    return user


@ErrorHandling
def insertUser(user:UserIn):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO Users (id,name,username,password,permit) VALUES (?, ?, ?, ?, ?)", (user.id, user.name, user.username, user.password, user.permit))
            conn.commit()

@ErrorHandling
def updateUser(user:User):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Users set name=?, username=?, password=?, permit=? where id=?", (user.name, user.username, user.password, user.permit, user.id))
            if cursor.rowcount == 0:
                raise NotFoundError("User not found")
            conn.commit()

@ErrorHandling
def deleteUser(user:User):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Delete from Users where id=?", (user.id,))
            if cursor.rowcount == 0:
                raise NotFoundError("User not found")
            conn.commit()

@ErrorHandling
def existUser(username:str):
    userId=None
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Users WHERE username = ?", (username,))
            for row in cursor.fetchall():
                return True
    return False


