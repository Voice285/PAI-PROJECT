def create_tables():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS categories
        category_id 
        name
        """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS complaints
        reference_no
        student_id
        complaint
        suggestion
        feedback
        subject
        description
        category_id
        suggested_category
        department_id
        assigned_to
        status
        created_at
        resolved_at
        """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS responses
        response_id
        reference_no
        staff_id
        comment
        created_at
        """)
    
    cur.execute("""
        CREATE TABLE IF NOT EXISTS status_history
        history_id
        reference_no
        old_status
        new_status
        changed_by
        changed_at
        """)

    conn.commit()
    conn.close()

    