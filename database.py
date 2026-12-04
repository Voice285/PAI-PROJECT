import sqlite3

database = "project.db"

def get_connection():
    conn = sqlite3.connect(database)
    conn.execute("PRAGMA foreign_keys = ON")
    conn.row_factory = sqlite3.Row
    return conn

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

# USERS TABLE

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT, 
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL,
        user_role TEXT NOT NULL,
        student_id TEXT,
        staff_id INTEGER,
        is_active INTEGER DEFAULT 1,
        FOREIGN KEY (student_id) REFERENCES students(student_id),
        FOREIGN KEY (staff_id) REFERENCES staff(staff_id)
        )
    """)

# STUDENTS TABLE
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
        student_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        department_id INTEGER, 
        FOREIGN KEY (department_id) REFERENCES departments(department_id) 
        )
    """)

# STAFF TABLE

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS staff (
        staff_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        designation TEXT, 
        department_id INTEGER, 
        FOREIGN KEY (department_id) REFERENCES departments(department_id)
        )
    """)

# DEPARTMENTS TABLE

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS departments (
        department_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE
        )
    """)

# CATEGORIES TABLE

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS categories (
        category_id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE 
        )
    """)
    
# COMPLAINTS TABLE

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS complaints (
        reference_no INTEGER PRIMARY KEY AUTOINCREMENT,
        type TEXT NOT NULL,
        subject TEXT NOT NULL,
        description TEXT NOT NULL, 
        suggested_category TEXT,
        status TEXT NOT NULL DEFAULT 'Submitted',
        created_at TEXT DEFAULT CURRENT_TIMESTAMP,
        resolved_at TEXT,
        assigned_to INTEGER,
        department_id INTEGER,
        student_id TEXT NOT NULL,
        category_id INTEGER,
        FOREIGN KEY (assigned_to) REFERENCES staff(staff_id),
        FOREIGN KEY (department_id) REFERENCES departments(department_id),
        FOREIGN KEY (student_id) REFERENCES students(student_id),    
        FOREIGN KEY (category_id) REFERENCES categories(category_id)
        )
    """)
        
# RESPONSES TABLE
        
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS responses (
        response_id INTEGER PRIMARY KEY AUTOINCREMENT,
        comment TEXT NOT NULL,
        created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        staff_id INTEGER NOT NULL,
        reference_no INTEGER NOT NULL,
        FOREIGN KEY (staff_id) REFERENCES staff(staff_id),
        FOREIGN KEY (reference_no) REFERENCES complaints(reference_no)
        )
    """)

# STATUS HISTORY TABLE
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS status_history (
        history_id INTEGER PRIMARY KEY AUTOINCREMENT,
        old_status TEXT,
        new_status TEXT NOT NULL,
        changed_by TEXT NOT NULL,
        changed_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
        reference_no INTEGER NOT NULL,
        FOREIGN KEY (reference_no) REFERENCES complaints(reference_no)
        )
    """) 
        
    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
    print("The Tables have been created successfully :)")


    