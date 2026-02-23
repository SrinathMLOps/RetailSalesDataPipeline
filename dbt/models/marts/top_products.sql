-- Top performing products
{{ config(materialized='table') }}

SELECT
    product,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_quantity_sold,
    SUM(total_amount) AS total_revenue,
    AVG(price) AS avg_price,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM {{ ref('fact_sales') }}
GROUP BY product
ORDER BY total_revenue DESC
