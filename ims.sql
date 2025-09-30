/* 
Project - Inventory Management System
File to create database
created by Dhvani Shukla
on 08/08/2025
 */

-- kill other connections
SELECT pg_terminate_backend(pg_stat_activity.pid)
FROM pg_stat_activity
WHERE pg_stat_activity.datname = 'ims' AND pid <> pg_backend_pid();
-- (re)create the database
DROP DATABASE IF EXISTS ims;
CREATE DATABASE ims;
-- connect via psql
\c ims

-- database configuration
SET statement_timeout = 0;
SET lock_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SET check_function_bodies = false;
SET client_min_messages = warning;
SET default_tablespace = '';
SET default_with_oids = false;


---
--- CREATE tables
---
--- Create categories table
CREATE TABLE categories (
    category_id SERIAL PRIMARY KEY,
    category_name TEXT UNIQUE NOT NULL,
    description TEXT
);

--- Create suppliers table.
CREATE TABLE suppliers (
    supplier_id SERIAL PRIMARY KEY,
    supplier_name VARCHAR(150) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    address TEXT
);

--- Create products table
CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    product_name VARCHAR(150) NOT NULL,
    description TEXT,
    price NUMERIC(10, 2) NOT NULL CHECK (price >= 0),
    reorder_level INT DEFAULT 0 CHECK (reorder_level >= 0),
    quantity_in_stock INT DEFAULT 0 CHECK (quantity_in_stock >= 0),
    category_id INT NOT NULL,
    supplier_id INT NOT NULL
);

--- Create customers table.
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    customer_name VARCHAR(150) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    address TEXT
);

--- Create orders table.
CREATE TABLE orders (
    order_id SERIAL PRIMARY KEY,
    order_date DATE,
    customer_id INT NOT NULL,
    status VARCHAR(50) DEFAULT 'Pending'
);

--- Create orders_products table.
CREATE TABLE orders_products (
    id SERIAL PRIMARY KEY,
    order_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 0 CHECK (quantity > 0),
    discount NUMERIC(10, 2) NOT NULL DEFAULT 0,
    price NUMERIC(10, 2) NOT NULL DEFAULT 0 CHECK (price >= 0)
);

--- Create purchases table
CREATE TABLE purchases (
    purchase_id SERIAL PRIMARY KEY,
    supplier_id INT NOT NULL,
    purchase_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    total_amount NUMERIC(12, 2) NOT NULL CHECK (total_amount >= 0)
);

--- Create purchases_products table
CREATE TABLE purchases_products (
    id SERIAL PRIMARY KEY,
    purchase_id INT NOT NULL,
    product_id INT NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    unit_cost NUMERIC(10, 2) NOT NULL CHECK (unit_cost >= 0)
);

---
--- Add foreign key constraints
---
-- Alter products table
ALTER TABLE products
ADD CONSTRAINT fk_products_categories 
FOREIGN KEY (category_id) 
REFERENCES categories (category_id);

ALTER TABLE products
ADD CONSTRAINT fk_products_suppliers 
FOREIGN KEY (supplier_id) 
REFERENCES suppliers (supplier_id);

--- Alter orders table.
ALTER TABLE orders
ADD CONSTRAINT fk_orders_customers 
FOREIGN KEY (customer_id) 
REFERENCES customers (customer_id);

--- Alter purchases table.
ALTER TABLE purchases
ADD CONSTRAINT fk_purchases_suppliers 
FOREIGN KEY (supplier_id) 
REFERENCES suppliers (supplier_id);

--- Alter orders_products table.
ALTER TABLE orders_products
ADD CONSTRAINT fk_orders_products_orders 
FOREIGN KEY (order_id) 
REFERENCES orders (order_id);

ALTER TABLE orders_products
ADD CONSTRAINT fk_orders_products_products 
FOREIGN KEY (product_id) 
REFERENCES products (product_id);

--- Alter purchases_products table.
ALTER TABLE purchases_products
ADD CONSTRAINT fk_purchases_products_purchases 
FOREIGN KEY (purchase_id) 
REFERENCES purchases (purchase_id);

ALTER TABLE purchases_products
ADD CONSTRAINT fk_purchases_products_products 
FOREIGN KEY (product_id) 
REFERENCES products (product_id);

--- Command ---
--- cat ims.sql | docker exec -i pg_container psql