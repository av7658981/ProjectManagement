from fastapi import APIRouter
from Service import ReportService


router = APIRouter()


@router.get("/report/size")
def getTasksSize():
    return ReportService.getTasksSize()


@router.get("/report/status")
def getTasksStatuse():
    return ReportService.getTasksStatuse()


@router.get("/report/taskOfDev")
def getTasksDeveloper():
    return ReportService.getTasksDeveloper()

