from Models.User import User
from environment import conn_str
import pyodbc
import bcrypt


users=[]

def getAllUsers():
    users = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Users")
            for row in cursor.fetchall():
                users.append(
                    User(id=row.Id, name=row.name, username=row.username, password=row.password, permit=row.permit))
    cursor.close()
    conn.close()
    return users


def getUserById(id):
    user=[]
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Users WHERE id = ?", (int(id),))
            for row in cursor.fetchall():
                user=(
                    User(id=row.Id, name=row.name, username=row.username, password=row.password, permit=row.permit))
    cursor.close()
    conn.close()
    return user


def insertUser(user:User):
    user.password=bcrypt.hashpw(user.password.encode('utf-8'),bcrypt.gensalt()).decode('utf-8')
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO Users (id,name,username,password,permit) VALUES (?, ?, ?, ?, ?)", (user.id, user.name, user.username, user.password, user.permit))
            conn.commit()
            # users = []
            # cursor.execute("SELECT * FROM Users")
            # for row in cursor.fetchall():
            #     users.append(User(id=row.Id, name=row.name, username=row.username, password=row.password, permit=row.permit))
    cursor.close()
    conn.close()


def updateUser(user:User):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Users set name=?, username=?, password=?, permit=? where id=?", (user.name, user.username, user.password, user.permit, user.id))
            conn.commit()
            # users = []
            # cursor.execute("SELECT * FROM Users")
            # for row in cursor.fetchall():
            #     users.append(User(id=row.Id, name=row.name, username=row.username, password=row.password, permit=row.permit))
    cursor.close()
    conn.close()


def deleteUser(user:User):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Delete from Users where id=?", (user.id,))
            conn.commit()
            # users = []
            # cursor.execute("SELECT * FROM Users")
            # for row in cursor.fetchall():
            #     users.append(User(id=row.Id, name=row.name, username=row.username, password=row.password, permit=row.permit))
    cursor.close()
    conn.close()

def existUser(user:User):
    userId=None
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Users WHERE username = ?", (user["username"],))
            for row in cursor.fetchall():
                userId=row.Id
    cursor.close()
    conn.close()
    if userId == None:
        return False
    return True


