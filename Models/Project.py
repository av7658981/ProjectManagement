import datetime

from pydantic import BaseModel, field_validator
from typing import Literal
from datetime import date

class Project(BaseModel):
    id:int
    title:str
    managerId:int
    description:str
    creationDate:date
    status:Literal["open","completed"]

    def __str__(self):
        return "project:"+str(self.id)+" ,title: "+self.title+" ,projectManager: "+ str(self.managerId)+" ,description: "+self.description+" ,creationDate: "+str(self.creationDate)+" ,status: "+self.status
