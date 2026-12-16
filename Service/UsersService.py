from Models import User
from Repository import Users,Login
from fastapi import Response


#users
def getAllUsers():
    return Users.getAllUsers()

def existUser(user:dict):
    return Users.existUser(user)


def login(response:Response,user:dict):
    return Login.login(response,user)



def getUserById(id:int):
    return Users.getUserById(id)


def insertUser(user: User.User):
    Users.insertUser(user)

def updateUser(user: User.User):
    Users.updateUser(user)


def deleteUser(user: User.User):
    Users.deleteUser(user)




