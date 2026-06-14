SET FOREIGN_KEY_CHECKS = 0;

-- -----------------------------------------
--  CREATE DATABASE
-- -----------------------------------------
CREATE DATABASE IF NOT EXISTS campus_cart;
USE campus_cart;

-- -----------------------------------------
--  ADMIN TABLE
-- -----------------------------------------
DROP TABLE IF EXISTS admin;
CREATE TABLE admin (
    admin_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    password VARCHAR(120) NOT NULL
);

-- Default Admin
INSERT INTO admin (name, email, password)
VALUES ('Super Admin', 'admin@gmail.com', 'admin123');


-- -----------------------------------------
--  STUDENT TABLE
-- -----------------------------------------
DROP TABLE IF EXISTS students;
CREATE TABLE students (
    student_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    department VARCHAR(120) NOT NULL,
    password VARCHAR(120) NOT NULL
);


-- -----------------------------------------
--  USER TABLE (BUYER)
-- -----------------------------------------
DROP TABLE IF EXISTS users;
CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(120) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    password VARCHAR(120) NOT NULL
);


-- -----------------------------------------
--  CATEGORY TABLE
-- -----------------------------------------
DROP TABLE IF EXISTS categories;
CREATE TABLE categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(120) NOT NULL UNIQUE
);

-- Default categories
INSERT INTO categories (category_name) VALUES
('Books'),
('Electronics'),
('Stationery'),
('Lab Items');


-- -----------------------------------------
--  PRODUCTS TABLE
-- -----------------------------------------
DROP TABLE IF EXISTS products;
CREATE TABLE products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    description TEXT NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    category_id INT NOT NULL,
    image_path VARCHAR(255),
    status ENUM('pending','approved','sold') DEFAULT 'pending',
    contact_phone VARCHAR(20) NOT NULL,

    -- UPI for QR payment
    upi_id VARCHAR(50) NOT NULL DEFAULT 'rrr11072000-1@okicici',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);
CREATE TABLE IF NOT EXISTS wishlist (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    product_id INT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
SET FOREIGN_KEY_CHECKS = 1;
