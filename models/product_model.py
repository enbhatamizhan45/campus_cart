from utils.db import get_db



# ---------------------------------------------------------
# UPLOAD PRODUCT (with UPI ID)
# ---------------------------------------------------------
def upload_product(student_id, title, desc, price, cat_id, image, phone, upi_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        INSERT INTO products 
        (student_id, title, description, price, category_id, image_path, status, contact_phone, upi_id)
        VALUES (%s, %s, %s, %s, %s, %s, 'pending', %s, %s)
    """, (student_id, title, desc, price, cat_id, image, phone, upi_id))

    conn.commit()
    cur.close()
    conn.close()


# ---------------------------------------------------------
# GET ALL CATEGORIES
# ---------------------------------------------------------
def get_categories():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM categories")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# ---------------------------------------------------------
# EDIT PRODUCT (with UPI ID)
# ---------------------------------------------------------
def edit_product(pid, title, desc, price, cat_id, phone, upi_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        UPDATE products 
        SET title=%s,
            description=%s,
            price=%s,
            category_id=%s,
            contact_phone=%s,
            upi_id=%s
        WHERE product_id=%s
    """, (title, desc, price, cat_id, phone, upi_id, pid))

    conn.commit()
    cur.close()
    conn.close()


# ---------------------------------------------------------
# DELETE PRODUCT
# ---------------------------------------------------------
def delete_product(pid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM products WHERE product_id=%s", (pid,))
    conn.commit()
    cur.close()
    conn.close()


# ---------------------------------------------------------
# MARK PRODUCT AS SOLD
# ---------------------------------------------------------
def mark_sold(pid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("UPDATE products SET status='sold' WHERE product_id=%s", (pid,))
    conn.commit()
    cur.close()
    conn.close()


# ---------------------------------------------------------
# GET PRODUCT DETAILS (used for view + QR payment)
# ---------------------------------------------------------
def get_product_details(pid):
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT 
            p.*,
            s.name AS student_name,
            c.category_name
        FROM products p
        JOIN students s ON p.student_id = s.student_id
        JOIN categories c ON p.category_id = c.category_id
        WHERE p.product_id = %s
    """, (pid,))
    
    data = cur.fetchone()
    cur.close()
    conn.close()
    return data


# ---------------------------------------------------------
# GET ALL APPROVED PRODUCTS (JOIN for user dashboard)
# ---------------------------------------------------------
def get_all_approved_products():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT 
            p.product_id,
            p.title,
            p.price,
            p.image_path,
            p.status,
            c.category_name,
            s.name AS student_name
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        JOIN students s ON p.student_id = s.student_id
        WHERE p.status = 'approved'
        ORDER BY p.product_id DESC
    """)
    
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# ---------------------------------------------------------
# GET ALL PENDING PRODUCTS FOR ADMIN (JOIN)
# ---------------------------------------------------------
def pending_products():
    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT 
            p.product_id,
            p.title,
            p.description,
            p.price,
            p.image_path,
            p.status,
            p.contact_phone,
            p.upi_id,

            s.name AS student_name,
            s.phone AS student_phone,
            s.department AS student_department,

            c.category_name

        FROM products p
        JOIN students s ON p.student_id = s.student_id
        JOIN categories c ON p.category_id = c.category_id
        WHERE p.status = 'pending'
        ORDER BY p.product_id DESC
    """)
    
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


# ---------------------------------------------------------
# APPROVE PRODUCT (Admin)
# ---------------------------------------------------------
def approve_product(pid):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("UPDATE products SET status='approved' WHERE product_id=%s", (pid,))
    conn.commit()
    cur.close()
    conn.close()
