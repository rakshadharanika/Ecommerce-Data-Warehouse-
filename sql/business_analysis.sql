
USE ecommerce_dw;

-- ==========================================
-- QUERY 1: TOTAL REVENUE
-- ==========================================

SELECT
    SUM(price) AS total_revenue
FROM fact_sales;


-- ==========================================
-- QUERY 2: TOTAL ORDERS
-- ==========================================

SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM fact_sales;


-- ==========================================
-- QUERY 3: TOTAL PRODUCTS SOLD
-- ==========================================

SELECT
    SUM(quantity) AS total_products_sold
FROM fact_sales;


-- ==========================================
-- QUERY 4: TOP 10 BEST-SELLING PRODUCTS
-- ==========================================

SELECT
    product_id,
    SUM(quantity) AS total_quantity,
    SUM(price) AS total_revenue
FROM fact_sales
GROUP BY product_id
ORDER BY total_quantity DESC
LIMIT 10;


-- ==========================================
-- QUERY 5: MONTHLY REVENUE
-- ==========================================

SELECT
    d.year,
    d.month,
    d.month_name,
    SUM(f.price) AS monthly_revenue
FROM fact_sales f
JOIN dim_date d
    ON f.date_id = d.date_id
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year, d.month;


-- ==========================================
-- QUERY 6: TOP 10 SELLERS
-- ==========================================

SELECT
    s.seller_id,
    s.seller_city,
    SUM(f.price) AS total_revenue
FROM fact_sales f
JOIN dim_seller s
    ON f.seller_id = s.seller_id
GROUP BY s.seller_id, s.seller_city
ORDER BY total_revenue DESC
LIMIT 10;


-- ==========================================
-- QUERY 7: PAYMENT METHOD ANALYSIS
-- ==========================================

SELECT
    payment_type,
    COUNT(*) AS total_transactions,
    SUM(payment_value) AS total_payment
FROM fact_payments
GROUP BY payment_type
ORDER BY total_payment DESC;
