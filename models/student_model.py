from database import get_db_connection

def add_student(name, age, email, course):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO students (name, age, email, course) VALUES (%s, %s, %s, %s) RETURNING id",
        (name, age, email, course)
    )
    row = cur.fetchone()
    if row is None:
        cur.close()
        conn.close()
        raise Exception("Failed to insert student")
    student_id = row["id"]  # ✅ Access by column name
    conn.commit()
    cur.close()
    conn.close()
    return student_id

def get_all_students():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, name, age, email, course FROM students ORDER BY id ASC")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def get_student_by_id(student_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "SELECT id, name, age, email, course FROM students WHERE id = %s",
        (student_id,)
    )
    row = cur.fetchone()
    cur.close()
    conn.close()
    return row

def update_student(student_id, name, age, email, course):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        "UPDATE students SET name=%s, age=%s, email=%s, course=%s WHERE id=%s",
        (name, age, email, course, student_id)
    )
    conn.commit()
    cur.close()
    conn.close()

def delete_student(student_id):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM students WHERE id = %s", (student_id,))
    conn.commit()
    cur.close()
    conn.close()
