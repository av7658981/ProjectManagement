from fastapi import APIRouter
from Models import Project
from Service import ProjectsService
from DTOs.ModelIn.ProjectIn import ProjectIn

router = APIRouter()


#projects
@router.get("/projects")
def getAllProjects():
    return ProjectsService.getAllProjects()


@router.get("/projects/{id}")
def getProjectById(id:int):
    return ProjectsService.getProjectById(id)

@router.post("/projects")
def insertProject(project: ProjectIn):
    ProjectsService.insertProject(project)
    return {"message": "Project inserted successfully"}


@router.put("/projects")
def updateProject(project: Project.Project):
    ProjectsService.updateProject(project)
    return {"message": "Project updated successfully"}


@router.put("/projects/status")
def updateProjectStatus(project: Project.Project):
    ProjectsService.updateProjectStatus(project)
    return {"message": "Project status updated successfully"}


@router.delete("/projects")
def deleteProject(project: Project.Project):
    ProjectsService.deleteProject(project)
    return {"message": "Project deleted successfully"}