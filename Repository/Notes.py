from datetime import datetime

from Models.Note import Note
from environment import conn_str
import pyodbc
from DTOs.ModelIn import NoteIn
from Models.MyError import NotFoundError
from Repository.DBErrorHandling import ErrorHandling


@ErrorHandling
def getAllNotes():
    notes = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Notes")
            for row in cursor.fetchall():
                notes.append(Note(id=row.Id, context=row.context, taskId=row.taskId, userId=row.userId,
                                  creationDate=row.creationDate))
    return notes


@ErrorHandling
def getNoteById(id:int):
    notes = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Notes WHERE id = ?", (int(id),))
            for row in cursor.fetchall():
                notes.append(Note(id=row.Id, context=row.context, taskId=row.taskId, userId=row.userId,
                                  creationDate=row.creationDate))
    return notes


@ErrorHandling
def insertNote(note:NoteIn.NoteIn):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO Notes (context, taskId, userId, creationDate) VALUES ( ?, ?, ?, ?)", (note.context, note.taskId, note.userId, datetime.now()))
            conn.commit()
            cursor.execute("SELECT * FROM Notes")


@ErrorHandling
def updateNote(note:Note):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Notes set context=?, taskId=?, userId=?, creationDate=? where id=?", (note.context, note.taskId, note.userId, note.creationDate, note.id))
            if cursor.rowcount == 0:
                raise NotFoundError("Note not found")
            conn.commit()
            cursor.execute("SELECT * FROM Notes")


@ErrorHandling
def deleteNote(note:Note):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Delete from Notes where id=?", (note.id,))
            if cursor.rowcount == 0:
                raise NotFoundError("Note not found")
            conn.commit()
            cursor.execute("SELECT * FROM Notes")
