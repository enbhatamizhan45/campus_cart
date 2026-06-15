from utils.db import get_db


def student_register(name, email, phone, dept, password):
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO students (name, email, phone, department, password)
            VALUES (%s, %s, %s, %s, %s)
        """, (name, email, phone, dept, password))
        conn.commit()
    except Exception as e:
        print("Database Insert Error:", e)
        conn.rollback()
        raise e
    finally:
        cur.close()
        conn.close()


def student_login(email, password):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("""
            SELECT * FROM students 
            WHERE email=%s AND password=%s
        """, (email, password))
        student = cur.fetchone()
        return student
    finally:
        cur.close()
        conn.close()


def get_my_products(student_id):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("""
            SELECT * FROM products 
            WHERE student_id=%s
        """, (student_id,))
        rows = cur.fetchall()
        return rows
    finally:
        cur.close()
        conn.close()
