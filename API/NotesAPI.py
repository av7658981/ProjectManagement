from fastapi import APIRouter ,Depends, HTTPException
from .Middlewares.Authority import autho
from Models import Note
from Service import NotesService
from DTOs.ModelIn.NoteIn import NoteIn

router = APIRouter()


#notes
@router.get("/notes")
def getAllNotes(currentUser=Depends(autho(3))):
    return NotesService.getAllNotes()

@router.get("/notes/{id}")
def getNoteById(id:int,currentUser=Depends(autho(3))):
    return NotesService.getNoteById(id)


@router.post("/notes")
def insertNote(note:NoteIn,currentUser=Depends(autho(2))):
    NotesService.insertNote(note,currentUser)
    return {"message": "Note inserted successfully"}


@router.put("/notes")
def updateNote(note: Note.Note,currentUser=Depends(autho(2))):
    NotesService.updateNote(note,currentUser)
    return {"message": "Note updated successfully"}

@router.delete("/notes")
def deleteNote(note: Note.Note,currentUser=Depends(autho(2))):
    NotesService.deleteNote(note,currentUser)
    return {"message": "Note deleted successfully"}
