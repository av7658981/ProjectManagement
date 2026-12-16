from typing import Literal

from pydantic import BaseModel


class ProjectIn(BaseModel):
    title: str
    managerId: int
    description: str
    status: Literal["open", "completed"] = "open"
