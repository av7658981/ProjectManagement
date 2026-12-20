from fastapi import APIRouter,Response, Request,Depends

from Models import User
from Service import UsersService
from DTOs.ModelIn.UserIn import UserIn,UserInConnection
from API.Middlewares.Authority import autho

router = APIRouter()


#users
@router.get("/users")
def getAllUsers(currentUser=Depends(autho(1))):
    return UsersService.getAllUsers()

@router.get("/users/exist")
def existUser(username:str,currentUser=Depends(autho(2))):
    return UsersService.existUser(username)


@router.get("/login")
def login(request:Request,response:Response,user:UserInConnection):
    return UsersService.login(response,user)



@router.get("/users/{id}")
def getUserById(id:int,currentUser=Depends(autho(3))):
    return UsersService.getUserById(id,currentUser)


@router.post("/users")
def insertUser(user: UserIn,currentUser=Depends(autho(1))):
    UsersService.insertUser(user)
    return {"message": "User inserted successfully"}

@router.put("/users")
def updateUser(user: User.User,currentUser=Depends(autho(2))):#give to developer update his details?
    UsersService.updateUser(user,currentUser)
    return {"message": "User updated successfully"}


@router.delete("/users")
def deleteUser(user: User.User,currentUser=Depends(autho(1))):
    UsersService.deleteUser(user)
    return {"message": "User deleted successfully"}




