from Models import User
from Models.CurrenrUser import CurrentUser
from Models.MyError import AccessError, DataError
from Repository import Users,Login
from fastapi import Response
from Mapper.UserMapper import to_out,to_out_list
from DTOs.ModelIn.UserIn import UserIn,UserInConnection
import bcrypt


#users
def getAllUsers():
    return to_out_list(Users.getAllUsers())


def existUser(username:str):
    return Users.existUser(username)


def login(response:Response,user:UserInConnection):
    return Login.login(response,user)



def getUserById(id:int,currentUser=None):
    if currentUser!=None and currentUser.permit!="admin":
        if currentUser.id!=id:
            raise AccessError
    return to_out(Users.getUserById(id))


def insertUser(user: UserIn):
    if existUser(user.username):
        return DataError
    user.password = bcrypt.hashpw(user.password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    Users.insertUser(user)

def updateUser(user: User.User,currentUser:CurrentUser):
    if currentUser.permit!="admin":
        if currentUser.id!=user.id or currentUser.permit!=user.permit:
            raise AccessError
    Muser = Users.getUserById(user.id)
    if existUser(Muser.username):
        return DataError
    Users.updateUser(user)


def deleteUser(user: User.User):
    Users.deleteUser(user)



