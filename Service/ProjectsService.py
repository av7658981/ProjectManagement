from Repository import Projects
from Models import Project



def getAllProjects():
    return Projects.getAllProjects()


def getProjectById(id:int):
    return Projects.getProjectById(id)

def insertProject(project: Project.Project):
    Projects.insertProject(project)


def updateProject(project: Project.Project):
    Projects.updateProject(project)


def updateProjectStatus(project: Project.Project):
    Projects.updateProjectStatus(project)


def deleteProject(project: Project.Project):
    Projects.deleteProject(project)
