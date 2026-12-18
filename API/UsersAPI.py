from fastapi import APIRouter,Response, Request
from Models import User
from Service import UsersService
from DTOs.ModelIn.UserIn import UserIn,UserInConnection
router = APIRouter()


#users
@router.get("/users")
def getAllUsers():
    return UsersService.getAllUsers()

@router.get("/users/exist")
def existUser(username:str):
    return UsersService.existUser(username)


@router.get("/login")
def login(request:Request,response:Response,user:UserInConnection):
    return UsersService.login(response,user)



@router.get("/users/{id}")
def getUserById(id:int):
    return UsersService.getUserById(id)


@router.post("/users")
def insertUser(user: UserIn):
    UsersService.insertUser(user)
    return {"message": "User inserted successfully"}

@router.put("/users")
def updateUser(user: User.User):
    UsersService.updateUser(user)
    return {"message": "User updated successfully"}


@router.delete("/users")
def deleteUser(user: User.User):
    UsersService.deleteUser(user)
    return {"message": "User deleted successfully"}




