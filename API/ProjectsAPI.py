from fastapi import APIRouter,Depends
from Models import Project
from Service import ProjectsService
from DTOs.ModelIn.ProjectIn import ProjectIn
from API.Middlewares.Authority import autho
router = APIRouter()


#projects
@router.get("/projects")
def getAllProjects(currentUser=Depends(autho(3))):
    return ProjectsService.getAllProjects()


@router.get("/projects/{id}")
def getProjectById(id:int,currentUser=Depends(autho(3))):
    return ProjectsService.getProjectById(id)

@router.post("/projects")
def insertProject(project: ProjectIn,currentUser=Depends(autho(1))):
    ProjectsService.insertProject(project)
    return {"message": "Project inserted successfully"}


@router.put("/projects")
def updateProject(project: Project.Project,currentUser=Depends(autho(1))):
    ProjectsService.updateProject(project)
    return {"message": "Project updated successfully"}


@router.put("/projects/status")
def updateProjectStatus(project: Project.Project,currentUser=Depends(autho(1))):
    ProjectsService.updateProjectStatus(project)
    return {"message": "Project status updated successfully"}


@router.delete("/projects")
def deleteProject(project: Project.Project,currentUser=Depends(autho(1))):
    ProjectsService.deleteProject(project)
    return {"message": "Project deleted successfully"}