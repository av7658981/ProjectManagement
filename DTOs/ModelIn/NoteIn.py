from pydantic import BaseModel


class NoteIn(BaseModel):
    taskId: int
    context: str
    userId: int
