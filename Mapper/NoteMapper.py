from datetime import datetime

from Models.Note import Note
from DTOs.ModelIn import NoteIn
from DTOs.ModelOut import NoteOut


def to_model(dto: NoteIn, id: int) -> Note:
    return Note(id=id, creationDate=datetime.now(), **dto.model_dump())


def to_out(model: Note) -> NoteOut:
    if model==[]:
        return model
    return NoteOut.model_validate(model)


def to_out_list(models: list[Note]) -> list[NoteOut]:
    if models==[]:
        return models
    return [to_out(m) for m in models]
