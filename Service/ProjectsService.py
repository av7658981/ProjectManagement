from Repository import Projects
from Models import Project
from Mapper.ProjectMapper import to_out_list,to_out
from DTOs.ModelIn import ProjectIn



def getAllProjects():
    return to_out_list(Projects.getAllProjects())


def getProjectById(id:int):
    return to_out(Projects.getProjectById(id))

def insertProject(project: ProjectIn.ProjectIn):
    Projects.insertProject(project)


def updateProject(project: Project.Project):
    Projects.updateProject(project)


def updateProjectStatus(project: Project.Project):
    Projects.updateProjectStatus(project)


def deleteProject(project: Project.Project):
    Projects.deleteProject(project)
