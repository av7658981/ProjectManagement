from pydantic import BaseModel, field_validator
from typing import Literal
from  datetime import date


class Task(BaseModel):
    id:int
    title:str
    projectId:int
    taskOwnerId:int |None
    description:str
    status:Literal["open","inTreatment","awaiting","returnedForRepair","completed"]
    priority:Literal[1,2,3,4,5,6,7,8,9,10]
    creationDate:date
    deadLine:date




    def __str__(self):
        return "task:"+str(self.id)+" ,title: "+self.title+" ,projectId: "+str(self.projectId)+" ,taskOwnerId: "+str(self.taskOwnerId)+" ,description: "+self.description+" ,status: "+self.status+" ,priority: "+str(self.priority)+" ,creationDate: "+str(self.creationDate)+" ,deadLine: "+str(self.deadLine)