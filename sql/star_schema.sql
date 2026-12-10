
-- 1. Create database
CREATE DATABASE IF NOT EXISTS ecommerce_dw;

USE ecommerce_dw;


-- 2. Customer Dimension
CREATE TABLE dim_customer (
    customer_id VARCHAR(50) PRIMARY KEY,
    customer_unique_id VARCHAR(50),
    customer_city VARCHAR(100),
    customer_state VARCHAR(10)
);


-- 3. Product Dimension
CREATE TABLE dim_product (
    product_id VARCHAR(50) PRIMARY KEY,
    product_category_name VARCHAR(100),
    product_name_length INT,
    product_description_length INT,
    product_photos_qty INT,
    product_weight_g FLOAT,
    product_length_cm FLOAT,
    product_height_cm FLOAT,
    product_width_cm FLOAT
);


-- 4. Date Dimension
CREATE TABLE dim_date (
    date_id DATE PRIMARY KEY,
    year INT,
    month INT,
    day INT,
    weekday INT,
    month_name VARCHAR(20)
);


-- 5. Payment Dimension
CREATE TABLE dim_payment (
    payment_type VARCHAR(30) PRIMARY KEY,
    payment_description VARCHAR(100)
);


-- 6. Seller Dimension
CREATE TABLE dim_seller (
    seller_id VARCHAR(50) PRIMARY KEY,
    seller_city VARCHAR(100),
    seller_state VARCHAR(10)
);


-- 7. Sales Fact Table
CREATE TABLE fact_sales (
    order_id VARCHAR(50),
    order_item_id INT,
    customer_id VARCHAR(50),
    product_id VARCHAR(50),
    date_id DATE,
    payment_type VARCHAR(30),
    seller_id VARCHAR(50),
    price DECIMAL(12,2),
    freight_value DECIMAL(12,2),
    quantity INT,

    PRIMARY KEY (order_id, order_item_id),

    FOREIGN KEY (customer_id)
        REFERENCES dim_customer(customer_id),

    FOREIGN KEY (product_id)
        REFERENCES dim_product(product_id),

    FOREIGN KEY (date_id)
        REFERENCES dim_date(date_id),

    FOREIGN KEY (payment_type)
        REFERENCES dim_payment(payment_type),

    FOREIGN KEY (seller_id)
        REFERENCES dim_seller(seller_id)
);
