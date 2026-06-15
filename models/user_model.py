
from utils.db import get_db



def add_to_wishlist(user_id, product_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO wishlist (user_id, product_id) VALUES (%s,%s)", (user_id, product_id))
    conn.commit()
    cur.close()
    conn.close()

def get_wishlist(user_id):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT p.* FROM wishlist w
        JOIN products p ON w.product_id = p.product_id
        WHERE w.user_id=%s
    """, (user_id,))
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data

def remove_from_wishlist(user_id, product_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM wishlist WHERE user_id=%s AND product_id=%s", (user_id, product_id))
    conn.commit()
    cur.close()
    conn.close()

def user_register(name, email, phone, password):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO users (name, email, phone, password)
        VALUES (%s, %s, %s, %s)
    """, (name, email, phone, password))
    conn.commit()
    cur.close()
    conn.close()

def user_login(email, password):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM users WHERE email=%s AND password=%s", (email, password))
    data = cur.fetchone()
    cur.close()
    conn.close()
    return data

def get_all_approved_products():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT p.*, c.category_name, s.name AS seller_name
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        JOIN students s ON p.student_id = s.student_id
        WHERE p.status='approved'
    """)
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data

def get_product_details(pid):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT p.*, c.category_name, s.name AS seller_name, 
               s.email AS seller_email, s.phone AS seller_phone
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        JOIN students s ON p.student_id = s.student_id
        WHERE p.product_id=%s
    """, (pid,))
    data = cur.fetchone()
    cur.close()
    conn.close()
    return data
