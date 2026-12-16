from pydantic import BaseModel,field_validator
from typing import Literal


class User(BaseModel):
    id: int
    name:str
    username:str#הוספת יחודיות
    password:str
    permit:Literal["admin","developer","viewer"]

    
    def __str__(self):
        return "name : "+self.name+"id : "+str(self.id)+"username : "+self.username+"password : "+self.password+"permit : "+self.permit
