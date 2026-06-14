from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.utils import secure_filename
import os
import qrcode

# Import Models
from models.admin_model import *
from models.student_model import *
from models.user_model import *
from models.product_model import *

app = Flask(__name__)
app.secret_key = "campuscart_secret_key"

# Folders
UPLOAD_FOLDER = "static/uploads/product_images/"
QR_FOLDER = "static/qr/"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(QR_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ----------------------------------------------------
# AUTO GENERATE UPI QR CODE
# ----------------------------------------------------
def generate_upi_qr(upi_id, amount, product_id):
    qr_path = f"{QR_FOLDER}product_{product_id}.png"
    upi_string = f"upi://pay?pa={upi_id}&pn=CampusCart&am={amount}&cu=INR"

    qr_img = qrcode.make(upi_string)
    qr_img.save(qr_path)

    return f"qr/product_{product_id}.png"


# ----------------------------------------------------
# HOME
# ----------------------------------------------------
@app.route("/")
def home():
    return render_template("index.html")


# ====================================================
# ADMIN ROUTES
# ====================================================

@app.route("/admin/login", methods=["GET", "POST"])
def admin_login_route():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        admin = admin_login(email, password)
        if admin:
            session["admin_id"] = admin["admin_id"]
            session["admin_name"] = admin["name"]
            return redirect(url_for("admin_dashboard_route"))
        else:
            flash("Invalid admin credentials", "danger")

    return render_template("admin/admin_login.html")


@app.route("/admin/register", methods=["GET", "POST"])
def admin_register_route():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        admin_register(name, email, password)
        flash("Admin Registered Successfully!", "success")
        return redirect(url_for("admin_login_route"))

    return render_template("admin/admin_register.html")


@app.route("/admin/logout")
def admin_logout_route():
    session.clear()
    return redirect(url_for("home"))


@app.route("/admin/dashboard")
def admin_dashboard_route():
    if "admin_id" not in session:
        return redirect(url_for("admin_login_route"))

    stats = dashboard_analytics()
    return render_template("admin/admin_dashboard.html", stats=stats)


@app.route("/admin/students")
def admin_students_route():
    if "admin_id" not in session:
        return redirect(url_for("admin_login_route"))

    data = get_students()
    return render_template("admin/manage_students.html", students=data)


@app.route("/admin/products/pending")
def admin_pending_products_route():
    if "admin_id" not in session:
        return redirect(url_for("admin_login_route"))

    data = pending_products()
    return render_template("admin/approve_products.html", products=data)


@app.route("/admin/product/approve/<int:id>")
def admin_approve_product_route(id):
    approve_product(id)
    return redirect(url_for("admin_pending_products_route"))


@app.route("/admin/product/delete/<int:id>")
def admin_delete_product_route(id):
    delete_product(id)
    return redirect(url_for("admin_pending_products_route"))


@app.route("/admin/categories", methods=["GET", "POST"])
def admin_categories_route():
    if "admin_id" not in session:
        return redirect(url_for("admin_login_route"))

    if request.method == "POST":
        name = request.form["category_name"]
        add_category(name)

    data = get_all_categories()
    return render_template("admin/manage_categories.html", categories=data)


@app.route("/admin/category/delete/<int:id>")
def delete_category_route(id):
    delete_category(id)
    return redirect(url_for("admin_categories_route"))


# ====================================================
# STUDENT ROUTES
# ====================================================

@app.route("/student/register", methods=["GET", "POST"])
def student_register_route():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        dept = request.form["department"]
        password = request.form["password"]

        student_register(name, email, phone, dept, password)
        flash("Student Registered!", "success")
        return redirect(url_for("student_login_route"))

    return render_template("student/student_register.html")


@app.route("/student/login", methods=["GET", "POST"])
def student_login_route():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        student = student_login(email, password)

        if student:
            session["student_id"] = student["student_id"]
            session["student_name"] = student["name"]
            return redirect(url_for("student_dashboard_route"))
        else:
            flash("Invalid credentials", "danger")

    return render_template("student/student_login.html")


@app.route("/student/logout")
def student_logout_route():
    session.clear()
    return redirect(url_for("home"))


@app.route("/student/dashboard")
def student_dashboard_route():
    if "student_id" not in session:
        return redirect(url_for("student_login_route"))

    products = get_my_products(session["student_id"])
    return render_template("student/student_dashboard.html", my_products=products)


@app.route("/student/upload", methods=["GET", "POST"])
def student_upload_product_route():
    if "student_id" not in session:
        return redirect(url_for("student_login_route"))

    categories = get_categories()

    if request.method == "POST":
        title = request.form["title"]
        desc = request.form["description"]
        price = request.form["price"]
        cat_id = request.form["category"]
        phone = request.form["phone"]
        upi_id = request.form["upi_id"]

        file = request.files["image"]
        filename = secure_filename(file.filename)
        file.save(os.path.join(app.config["UPLOAD_FOLDER"], filename))

        upload_product(session["student_id"], title, desc, price, cat_id, filename, phone, upi_id)
        flash("Product submitted for admin approval!", "info")
        return redirect(url_for("student_dashboard_route"))

    return render_template("student/upload_product.html", categories=categories)


@app.route("/student/product/edit/<int:id>", methods=["GET", "POST"])
def student_edit_product_route(id):
    categories = get_categories()

    if request.method == "POST":
        title = request.form["title"]
        desc = request.form["description"]
        price = request.form["price"]
        cat_id = request.form["category"]
        phone = request.form["phone"]
        upi_id = request.form["upi_id"]

        edit_product(id, title, desc, price, cat_id, phone, upi_id)
        return redirect(url_for("student_dashboard_route"))

    conn = get_db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM products WHERE product_id=%s", (id,))
    product = cur.fetchone()
    cur.close()
    conn.close()

    return render_template("student/edit_product.html", product=product, categories=categories)


@app.route("/student/product/delete/<int:id>")
def student_delete_product_route(id):
    delete_product(id)
    return redirect(url_for("student_dashboard_route"))


@app.route("/student/product/sold/<int:id>")
def student_mark_sold_route(id):
    mark_sold(id)
    return redirect(url_for("student_dashboard_route"))


# ====================================================
# USER ROUTES
# ====================================================

# ====================================================
# USER ROUTES
# ====================================================

@app.route("/user/register", methods=["GET", "POST"])
def user_register_route():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]

        user_register(name, email, phone, password)
        flash("User Registered!", "success")
        return redirect(url_for("user_login_route"))

    return render_template("user/user_register.html")


@app.route("/user/login", methods=["GET", "POST"])
def user_login_route():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        user = user_login(email, password)

        if user:
            session["user_id"] = user["user_id"]
            session["user_name"] = user["name"]
            return redirect(url_for("user_dashboard_route"))
        else:
            flash("Invalid Login", "danger")

    return render_template("user/user_login.html")


@app.route("/user/logout")
def user_logout_route():
    session.clear()
    return redirect(url_for("home"))


@app.route("/user/dashboard")
def user_dashboard_route():
    if "user_id" not in session:
        return redirect(url_for("user_login_route"))

    products = get_all_approved_products()
    categories = get_categories()

    # 🔥 Wishlist Count for Icon Badge
    wishlist_items = get_wishlist(session["user_id"])
    wishlist_count = len(wishlist_items)

    return render_template(
        "user/user_dashboard.html",
        products=products,
        categories=categories,
        wishlist_count=wishlist_count
    )


@app.route("/user/product/<int:id>")
def user_view_product_route(id):
    product = get_product_details(id)
    return render_template("user/view_product.html", product=product)


@app.route("/user/contact/<int:id>")
def user_contact_route(id):
    product = get_product_details(id)
    return render_template("user/contact_seller.html", info=product)


@app.route("/user/buy/<int:id>")
def user_buy_route(id):
    product = get_product_details(id)

    qr_file = generate_upi_qr(
        product["upi_id"],
        product["price"],
        product["product_id"]
    )

    return render_template("user/payment.html", product=product, qr_image=qr_file)


# ================== WISHLIST ==================

@app.route("/user/wishlist/add/<int:product_id>")
def add_wishlist_route(product_id):
    if "user_id" not in session:
        return redirect(url_for("user_login_route"))

    add_to_wishlist(session["user_id"], product_id)
    flash("Added to Wishlist!", "success")
    return redirect(url_for("user_dashboard_route"))


@app.route("/user/wishlist")
def wishlist_route():
    if "user_id" not in session:
        return redirect(url_for("user_login_route"))

    items = get_wishlist(session["user_id"])
    return render_template("user/wishlist.html", wishlist=items)


@app.route("/user/wishlist/remove/<int:product_id>")
def remove_wishlist_route(product_id):
    if "user_id" not in session:
        return redirect(url_for("user_login_route"))

    remove_from_wishlist(session["user_id"], product_id)
    flash("Removed from Wishlist!", "danger")
    return redirect(url_for("wishlist_route"))

# ----------------------------------------------------
# RUN SERVER
# ----------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
