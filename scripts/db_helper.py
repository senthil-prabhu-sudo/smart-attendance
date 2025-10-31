# scripts/db_helper.py
import sqlite3
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "db" / "attendance.db"

def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        roll TEXT
    );
    ''')
    c.execute('''
    CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        name TEXT,
        roll TEXT,
        date TEXT,
        time TEXT,
        UNIQUE(student_id, date),
        FOREIGN KEY(student_id) REFERENCES students(id)
    );
    ''')
    conn.commit()
    conn.close()

def add_student(name, roll=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    try:
        c.execute('INSERT OR IGNORE INTO students (name, roll) VALUES (?,?)', (name, roll))
        conn.commit()
    finally:
        conn.close()

def get_student_id_by_name(name):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id, roll FROM students WHERE name=?', (name,))
    row = c.fetchone()
    conn.close()
    if row:
        return row[0], row[1]
    return None, None

def mark_attendance(name):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    student_id, roll = get_student_id_by_name(name)
    if student_id is None:
        # if student not in DB, add them
        add_student(name)
        student_id, roll = get_student_id_by_name(name)
    date_str = datetime.now().strftime('%Y-%m-%d')
    time_str = datetime.now().strftime('%H:%M:%S')
    try:
        c.execute('INSERT OR IGNORE INTO attendance (student_id, name, roll, date, time) VALUES (?,?,?,?,?)',
                  (student_id, name, roll, date_str, time_str))
        conn.commit()
        inserted = c.rowcount
    finally:
        conn.close()
    # rowcount for sqlite with INSERT OR IGNORE may be 0 if already exists
    return inserted != 0

def get_attendance_by_date(date_str=None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    if date_str is None:
        date_str = datetime.now().strftime('%Y-%m-%d')
    c.execute('SELECT name, roll, time FROM attendance WHERE date=?', (date_str,))
    rows = c.fetchall()
    conn.close()
    return rows

if __name__ == "__main__":
    init_db()
    print("DB initialized.")
