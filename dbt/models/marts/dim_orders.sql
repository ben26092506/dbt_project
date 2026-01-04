WITH orders AS(

    SELECT
        order_id,
        customer_id,
        order_status,
        order_purchase_ts,
        order_approved_at_ts,
        order_delivered_carrier_ts,
        order_delivered_customer_ts,
        order_estimated_delivery_ts

    FROM {{ ref('stg_orders') }}
)

SELECT
    {{ dbt_utils.generate_surrogate_key(['order_id']) }} AS order_key,
    o.order_id,
    c.customer_key,
    o.order_status,
    o.order_purchase_ts,
    o.order_approved_at_ts,
    o.order_delivered_carrier_ts,
    o.order_delivered_customer_ts,
    o.order_estimated_delivery_ts,    
-- Date Keys (für Star Schema Joins)
    TO_CHAR(o.order_purchase_ts::date, 'YYYYMMDD')::INT
        AS order_purchase_date_key,
    TO_CHAR(o.order_approved_at_ts::date, 'YYYYMMDD')::INT
        AS order_approved_date_key,
    TO_CHAR(o.order_delivered_carrier_ts::date, 'YYYYMMDD')::INT
        AS order_delivered_carrier_date_key,
    TO_CHAR(o.order_delivered_customer_ts::date, 'YYYYMMDD')::INT
        AS order_delivered_customer_date_key,
    TO_CHAR(o.order_estimated_delivery_ts::date, 'YYYYMMDD')::INT
        AS order_estimated_delivery_date_key,
-- Durations
    DATE_PART(
        'day',
        o.order_delivered_customer_ts - o.order_purchase_ts
    ) AS delivery_duration_days,
    DATE_PART(
        'day',
        o.order_delivered_customer_ts - o.order_approved_at_ts
    ) AS fulfillment_duration_days,
    DATE_PART(
        'day',
        o.order_estimated_delivery_ts - o.order_delivered_customer_ts
    ) AS delivery_delay_days

FROM orders o
LEFT JOIN {{ ref('dim_customers') }} c
    ON o.customer_id = c.customer_id

