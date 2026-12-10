USE ecommerce_dw;

-- VIEW 1: Overall Sales Summary
CREATE OR REPLACE VIEW vw_sales_summary AS
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(*) AS total_items_sold,
    SUM(price) AS total_sales,
    SUM(freight_value) AS total_freight
FROM fact_sales;


-- VIEW 2: Monthly Sales
CREATE OR REPLACE VIEW vw_monthly_sales AS
SELECT
    d.year,
    d.month,
    d.month_name,
    SUM(f.price) AS monthly_sales
FROM fact_sales f
JOIN dim_date d
    ON f.date_id = d.date_id
GROUP BY d.year, d.month, d.month_name;


-- VIEW 3: Top Selling Products
CREATE OR REPLACE VIEW vw_top_products AS
SELECT
    p.product_id,
    p.product_category_name,
    SUM(f.quantity) AS total_quantity,
    SUM(f.price) AS total_sales
FROM fact_sales f
JOIN dim_product p
    ON f.product_id = p.product_id
GROUP BY p.product_id, p.product_category_name;


-- VIEW 4: Seller Performance
CREATE OR REPLACE VIEW vw_seller_performance AS
SELECT
    s.seller_id,
    s.seller_city,
    s.seller_state,
    SUM(f.price) AS total_sales,
    COUNT(DISTINCT f.order_id) AS total_orders
FROM fact_sales f
JOIN dim_seller s
    ON f.seller_id = s.seller_id
GROUP BY s.seller_id, s.seller_city, s.seller_state;


-- VIEW 5: Payment Analysis
CREATE OR REPLACE VIEW vw_payment_analysis AS
SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    SUM(payment_value) AS total_payment
FROM fact_payments
GROUP BY payment_type;