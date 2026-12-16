from datetime import datetime

from Models.Note import Note
from DTO.ModelIn import NoteIn
from DTO.ModelOut import NoteOut


def to_model(dto: NoteIn, id: int) -> Note:
    return Note(id=id, creationDate=datetime.now(), **dto.model_dump())


def to_out(model: Note) -> NoteOut:
    return NoteOut.model_validate(model)


def to_out_list(models: list[Note]) -> list[NoteOut]:
    return [to_out(m) for m in models]
