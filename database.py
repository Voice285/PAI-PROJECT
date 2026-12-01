import sqlite3

DB_NAME = "project.db"

def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
        user_id TEXT NOT NULL AUTOINCREMENT
        username TEXT NOT NULL UNIQUE 
        password_hash 
        role
        linked_student
        staff_id
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students(
        student_enrollment
        name 
        department_id
        email
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS staff(   
        staff_id
        name
        department_id
        designation
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS departments (
        department_id INTEGER PRIMARY KEY AUTOINCREMENT
        name TEXT NOT NULL UNIQUE
        )
    """
    )