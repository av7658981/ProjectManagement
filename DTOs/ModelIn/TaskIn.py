from datetime import date
from typing import Literal, Optional

from pydantic import BaseModel


class TaskIn(BaseModel):
    title: str
    projectId: int
    taskOwnerId: Optional[int] = None
    description: str
    status: Literal["open", "inTreatment", "awaiting", "returnedForRepair", "completed"] = "open"
    priority: Literal[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    deadLine: date
