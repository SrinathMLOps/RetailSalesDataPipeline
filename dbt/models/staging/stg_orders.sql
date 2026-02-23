-- Staging layer: Clean reference to source data
{{ config(materialized='view') }}

SELECT
    order_id,
    customer_id,
    product,
    price,
    quantity,
    total_amount,
    order_date,
    country,
    loaded_at
FROM {{ source('staging', 'stg_orders') }}
