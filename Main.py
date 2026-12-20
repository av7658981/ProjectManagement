import uvicorn
from fastapi import FastAPI
from API import NotesAPI , ProjectsAPI,UsersAPI,TasksAPI,ReportAPI
# from Repository import Users, Tasks, Projects, Notes
# from Models import Note, User, Task, Project
from API.Middlewares.Authority import authority
from API.Middlewares.Logging import logging
from API.RegisterErrorHandlers import RegisterErrorHandlers


myServer=FastAPI()

RegisterErrorHandlers(myServer)

myServer.middleware("http")(authority)
myServer.middleware("http")(logging)


myServer.include_router(NotesAPI.router)

myServer.include_router(ProjectsAPI.router)

myServer.include_router(UsersAPI.router)

myServer.include_router(TasksAPI.router)

myServer.include_router(TasksAPI.router)


myServer.include_router(ReportAPI.router)



if __name__ == '__main__':
    uvicorn.run(myServer,host="127.0.0.1",port=8000)



