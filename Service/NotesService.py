from Models.CurrenrUser import CurrentUser
from Models.MyError import AccessError
from Repository import Notes,Tasks
from Models import Note
from Mapper.NoteMapper import to_out,to_out_list
from DTOs.ModelIn import NoteIn


def getAllNotes():
    return to_out_list(Notes.getAllNotes())

def getNoteById(id:int):
    return to_out(Notes.getNoteById(id))


def insertNote(note: NoteIn.NoteIn):
    Notes.insertNote(note)



def updateNote(note: Note.Note):
    Notes.updateNote(note)


def deleteNote(note: Note.Note,currentUser:CurrentUser):
    if currentUser.permit!="admin":
        if Tasks.getTaskById((note.taskId)).taskOwnerId!=currentUser.id:
            return AccessError
    Notes.deleteNote(note)
