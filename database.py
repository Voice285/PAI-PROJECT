import sqlite3

database = "project.db"

def get_connection():
    conn = sqlite3.connect(database)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
        user_id INTEGER PRIMARY KEY AUTOINCREMENT, 
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        user_role TEXT NOT NULL,
        student_id TEXT,
        staff_id INTEGER,
        FOREIGN KEY (student_id) REFERENCES students(student_id),
        FOREIGN KEY (staff_id) REFERENCES staff(staff_id)
        )
    """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
        student_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        department_id INTEGER, 
        FOREIGN KEY (department_id) REFERENCES departments(department_id) 
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS staff(
        staff_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        designation TEXT, 
        department_id INTEGER, 
        FOREIGN KEY (department_id) REFERENCES departments(department_id)
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS departments (
        department_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE
        )
    """)

    