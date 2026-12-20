from Repository import Projects,GetCertainTask
from Models import Project
from Mapper.ProjectMapper import to_out_list,to_out
from DTOs.ModelIn import ProjectIn
from Service.ErrorHandling import require_project, require_user
from Models.MyError import BusinessRuleError, ConflictError




def getAllProjects():
    return to_out_list(Projects.getAllProjects())


def getProjectById(id:int):
    return to_out(require_project(id))

def insertProject(project: ProjectIn.ProjectIn):
    require_user(project.managerId)
    Projects.insertProject(project)


def updateProject(project: Project.Project):
    require_user(project.managerId)
    Projects.updateProject(project)


def updateProjectStatus(project: Project.Project):
    if project.status == "completed":
        unfinished = [t for t in GetCertainTask.getTasksByProjectId(project.id)
                      if t.status != "completed"]
        if unfinished:
            raise BusinessRuleError(f"Cannot complete the project: {len(unfinished)} task(s) are not completed")
    Projects.updateProjectStatus(project)


def deleteProject(project: Project.Project):
    if GetCertainTask.getTasksByProjectId(project.id):
        raise ConflictError("Cannot delete a project that still has tasks")
    Projects.deleteProject(project)
