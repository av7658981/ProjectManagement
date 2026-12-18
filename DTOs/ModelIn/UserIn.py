from typing import Literal

from pydantic import BaseModel


class UserIn(BaseModel):
    id:int
    name: str
    username: str
    password: str
    permit: Literal["admin", "developer", "viewer"]


class UserInConnection(BaseModel):
    username: str
    password: str
