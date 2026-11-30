import sqlite3
from contextlib import closing

DB = "notes.db"


def add_note(text):
    with closing(sqlite3.connect(DB)) as conn, conn:
        conn.execute("CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, text TEXT)")
        conn.execute("INSERT INTO notes (text) VALUES (?)", (text,))


def list_notes():
    with closing(sqlite3.connect(DB)) as conn:
        return [row[0] for row in conn.execute("SELECT text FROM notes ORDER BY id")]
