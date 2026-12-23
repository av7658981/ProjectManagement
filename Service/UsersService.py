from fastapi import Response
from Models import User
from Models.CurrenrUser import CurrentUser
from Models.MyError import AccessError, ConflictError
from Repository import Users,Login,GetCertainTask
from Mapper.UserMapper import to_out,to_out_list
from DTOs.ModelIn.UserIn import UserIn,UserInConnection
from Service.ErrorHandling import require_user
import bcrypt


#users
def getAllUsers():
    return to_out_list(Users.getAllUsers())


def existUser(username:str):
    return Users.existUser(username)


def login(response:Response,user:UserInConnection):
    return Login.login(response,user)



def getUserById(id:int,currentUser=None):
    if currentUser is not None and currentUser.permit!="admin":
        if currentUser.id!=id:
            raise AccessError("You can only view your own details")
    return to_out(require_user(id))


def insertUser(user: UserIn):
    if existUser(user.username):
        raise ConflictError("Username already exists")
    user.password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    Users.insertUser(user)

def updateUser(user: User.User,currentUser:CurrentUser):
    if currentUser.permit!="admin":
        if currentUser.id!=user.id or currentUser.permit!=user.permit:
            raise AccessError("You can only update your own details")
    Muser = require_user(user.id)
    if user.username != Muser.username and existUser(user.username):
        raise ConflictError("Username already exists")
    user.password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    Users.updateUser(user)


def deleteUser(user: User.User):
    if GetCertainTask.getTasksByTaskOwnerId(user.id):
        raise ConflictError("Cannot delete a user who still owns tasks")
    Users.deleteUser(user)



