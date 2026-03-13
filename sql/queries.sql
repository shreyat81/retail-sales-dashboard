-- SQL queries for interacting with the retail sales database

-- Query to get total sales by product
SELECT product_id, SUM(sales_amount) AS total_sales
FROM sales
GROUP BY product_id;

-- Query to get sales trends over time
SELECT DATE(sale_date) AS sale_date, SUM(sales_amount) AS total_sales
FROM sales
GROUP BY sale_date
ORDER BY sale_date;

-- Query to get top-selling products
SELECT product_id, SUM(sales_amount) AS total_sales
FROM sales
GROUP BY product_id
ORDER BY total_sales DESC
LIMIT 10;

-- Query to get sales by region
SELECT region, SUM(sales_amount) AS total_sales
FROM sales
GROUP BY region;

-- Query to get average sales per transaction
SELECT AVG(sales_amount) AS average_sales
FROM sales;