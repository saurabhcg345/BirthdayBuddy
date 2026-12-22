
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "data" / "birthdays.db"

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS birthdays (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                dob TEXT NOT NULL,
                relationship TEXT,
                phone TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_birthday_name
            ON birthdays(name)
        """)

def add_birthday(name, dob, relationship="", phone="", notes=""):
    with get_connection() as conn:
        conn.execute("""
            INSERT INTO birthdays
            (name, dob, relationship, phone, notes)
            VALUES (?, ?, ?, ?, ?)
        """, (name, dob, relationship, phone, notes))

def get_all_birthdays():
    with get_connection() as conn:
        return conn.execute("""
            SELECT * FROM birthdays
            ORDER BY name COLLATE NOCASE
        """).fetchall()

def get_birthday(birthday_id):
    with get_connection() as conn:
        return conn.execute("""
            SELECT * FROM birthdays WHERE id = ?
        """, (birthday_id,)).fetchone()

def update_birthday(birthday_id, name, dob, relationship="", phone="", notes=""):
    with get_connection() as conn:
        conn.execute("""
            UPDATE birthdays
            SET name = ?, dob = ?, relationship = ?, phone = ?, notes = ?
            WHERE id = ?
        """, (name, dob, relationship, phone, notes, birthday_id))

def delete_birthday(birthday_id):
    with get_connection() as conn:
        conn.execute("""
            DELETE FROM birthdays WHERE id = ?
        """, (birthday_id,))

# Initialize database when this module is imported
initialize_database()