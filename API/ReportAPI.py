from fastapi import APIRouter,Depends

from API.Middlewares.Authority import autho
from Service import ReportService


router = APIRouter()


@router.get("/report/size")
def getTasksSize(currentUser=Depends(autho(3))):
    return ReportService.getTasksSize()


@router.get("/report/status")
def getTasksStatuse(currentUser=Depends(autho(3))):
    return ReportService.getTasksStatuse()


@router.get("/report/taskOfDev")
def getTasksDeveloper(currentUser=Depends(autho(3))):
    return ReportService.getTasksDeveloper()

