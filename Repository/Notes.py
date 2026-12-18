from datetime import datetime

from Models.Note import Note
from environment import conn_str
import pyodbc
from DTOs.ModelIn import NoteIn



def getAllNotes():
    notes = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Notes")
            for row in cursor.fetchall():
                notes.append(Note(id=row.Id, context=row.context, taskId=row.taskId, userId=row.userId,
                                  creationDate=row.creationDate))
    cursor.close()
    conn.close()
    return notes


def getNoteById(id:int):
    notes = []
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM Notes WHERE id = ?", (int(id),))
            for row in cursor.fetchall():
                notes.append(Note(id=row.Id, context=row.context, taskId=row.taskId, userId=row.userId,
                                  creationDate=row.creationDate))
    cursor.close()
    conn.close()
    return notes


def insertNote(note:NoteIn.NoteIn):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("INSERT INTO Notes (context, taskId, userId, creationDate) VALUES ( ?, ?, ?, ?)", (note.context, note.taskId, note.userId, datetime.now()))
            conn.commit()
            cursor.execute("SELECT * FROM Notes")
    cursor.close()
    conn.close()


def updateNote(note:Note):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Update Notes set context=?, taskId=?, userId=?, creationDate=? where id=?", (note.context, note.taskId, note.userId, note.creationDate, note.id))
            conn.commit()
            cursor.execute("SELECT * FROM Notes")
    cursor.close()
    conn.close()



def deleteNote(note:Note):
    with pyodbc.connect(conn_str) as conn:
        with conn.cursor() as cursor:
            cursor.execute("Delete from Notes where id=?", (note.id,))
            conn.commit()
            cursor.execute("SELECT * FROM Notes")
    cursor.close()
    conn.close()
