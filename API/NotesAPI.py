from fastapi import APIRouter
from Models import Note
from Service import NotesService
from DTOs.ModelIn.NoteIn import NoteIn

router = APIRouter()


#notes
@router.get("/notes")
def getAllNotes():
    return NotesService.getAllNotes()

@router.get("/notes/{id}")
def getNoteById(id:int):
    return NotesService.getNoteById(id)


@router.post("/notes")
def insertNote(note:NoteIn):
    NotesService.insertNote(note)
    return {"message": "Note inserted successfully"}


@router.put("/notes")
def updateNote(note: Note.Note):
    NotesService.updateNote(note)
    return {"message": "Note updated successfully"}

@router.delete("/notes")
def deleteNote(note: Note.Note):
    NotesService.deleteNote(note)
    return {"message": "Note deleted successfully"}
