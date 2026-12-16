from Repository import Notes
from Models import Note
from Mapper.NoteMapper import to_model,to_out,to_out_list
from DTOs.ModelIn import NoteIn


def getAllNotes():
    return to_out_list(Notes.getAllNotes())

def getNoteById(id:int):
    return to_out(Notes.getNoteById(id))


def insertNote(note: NoteIn.NoteIn):
    Notes.insertNote(note)



def updateNote(note: Note.Note):
    Notes.updateNote(note)


def deleteNote(note: Note.Note):
    Notes.deleteNote(note)
