-- Revenue breakdown by country
{{ config(materialized='table') }}

SELECT
    country,
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(total_amount) AS total_revenue,
    AVG(total_amount) AS avg_order_value,
    SUM(quantity) AS total_items_sold
FROM {{ ref('fact_sales') }}
GROUP BY country
ORDER BY total_revenue DESC
