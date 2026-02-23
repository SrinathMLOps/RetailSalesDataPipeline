-- Core sales fact table
{{ config(materialized='table') }}

SELECT
    order_id,
    customer_id,
    product,
    price,
    quantity,
    total_amount,
    order_date,
    country,
    EXTRACT(YEAR FROM order_date) AS order_year,
    EXTRACT(MONTH FROM order_date) AS order_month,
    EXTRACT(DAY FROM order_date) AS order_day,
    TO_CHAR(order_date, 'Day') AS order_day_name
FROM {{ ref('stg_orders') }}
