from utils.db import get_db


def admin_login(email, password):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM admin WHERE email=%s AND password=%s", (email, password))
    data = cur.fetchone()
    cur.close()
    conn.close()
    return data

def admin_register(name, email, password):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO admin (name, email, password) VALUES (%s, %s, %s)",
                (name, email, password))
    conn.commit()
    cur.close()
    conn.close()

def get_students():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM students")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data

def pending_products():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT p.*, s.name AS student_name, c.category_name
        FROM products p 
        JOIN students s ON p.student_id = s.student_id
        JOIN categories c ON p.category_id = c.category_id
        WHERE p.status='pending'
    """)
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data

def approve_product(pid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("UPDATE products SET status='approved' WHERE product_id=%s", (pid,))
    conn.commit()
    cur.close()
    conn.close()

def delete_product(pid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE product_id=%s", (pid,))
    conn.commit()
    cur.close()
    conn.close()

def get_all_categories():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM categories")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

def add_category(name):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO categories (category_name) VALUES (%s)", (name,))
    conn.commit()
    cur.close()
    conn.close()

def delete_category(cid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM categories WHERE category_id=%s", (cid,))
    conn.commit()
    cur.close()
    conn.close()


def dashboard_analytics():
    conn = get_db()
    cur = conn.cursor(dictionary=True)

    analytics = {}

    cur.execute("SELECT COUNT(*) AS total FROM students")
    analytics["students"] = cur.fetchone()["total"]

    cur.execute("SELECT COUNT(*) AS total FROM categories")
    analytics["categories"] = cur.fetchone()["total"]

    cur.execute("SELECT COUNT(*) AS total FROM products")
    analytics["products"] = cur.fetchone()["total"]

    cur.execute("SELECT COUNT(*) AS total FROM products WHERE status='approved'")
    analytics["approved"] = cur.fetchone()["total"]

    cur.execute("SELECT COUNT(*) AS total FROM products WHERE status='pending'")
    analytics["pending"] = cur.fetchone()["total"]

    cur.execute("SELECT COUNT(*) AS total FROM products WHERE status='sold'")
    analytics["sold"] = cur.fetchone()["total"]

    cur.execute('''
        SELECT c.category_name, COUNT(*) AS total
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        GROUP BY c.category_name
    ''')
    analytics["category_stats"] = cur.fetchall()

    cur.close()
    conn.close()
    return analytics
