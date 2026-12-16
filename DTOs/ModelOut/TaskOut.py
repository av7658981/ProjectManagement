from datetime import date
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict


class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    projectId: int
    taskOwnerId: Optional[int]
    description: str
    status: Literal["open", "inTreatment", "awaiting", "returnedForRepair", "completed"]
    priority: Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    creationDate: date
    deadLine: date
