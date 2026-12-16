from pydantic import BaseModel, field_validator
from datetime import datetime

class Note(BaseModel):
    id: int
    taskId:int
    context: str
    userId:int
    creationDate:datetime

    def __str__(self):
        return "id : " + str(self.id)+", context : " + self.context+", taskId : " + str(self.taskId)+", userId : " + str(self.userId)+", creationDate : " + str(self.creationDate)