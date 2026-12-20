from typing import Literal
from pydantic import BaseModel, field_validator



class CurrentUser(BaseModel):
    id: int
    permit: Literal["admin", "developer", "viewer"]

