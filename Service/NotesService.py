from Models.CurrenrUser import CurrentUser
from Models.MyError import AccessError
from Repository import Notes,Tasks
from Models import Note
from Mapper.NoteMapper import to_out,to_out_list
from DTOs.ModelIn import NoteIn
from Service.ErrorHandling import require_note, require_task, require_user


def getAllNotes():
    return to_out_list(Notes.getAllNotes())

def getNoteById(id:int):
    return to_out(require_note(id))


def insertNote(note: NoteIn.NoteIn,currentUser: CurrentUser):
    if currentUser.permit != "admin" and note.userId != currentUser.id:
        raise AccessError("You can only add notes in your own name")
    require_task(note.taskId)
    require_user(note.userId)
    Notes.insertNote(note)



def updateNote(note: Note.Note,currentUser: CurrentUser):
    existing = require_note(note.id)
    if currentUser.permit != "admin" and existing.userId != currentUser.id:
        raise AccessError("You can only edit your own notes")
    require_task(note.taskId)
    Notes.updateNote(note)


def deleteNote(note: Note.Note,currentUser:CurrentUser):
    existing = require_note(note.id)
    if currentUser.permit != "admin":
        if require_task(existing.taskId).taskOwnerId != currentUser.id:
            raise AccessError("Only the task owner can delete its notes")
    Notes.deleteNote(existing)
