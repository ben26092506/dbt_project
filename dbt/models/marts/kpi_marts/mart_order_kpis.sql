WITH order_items AS(

    SELECT *
    FROM {{ ref('fact_order_items') }}
),

orders AS(

    SELECT *
    FROM {{ ref('dim_orders') }}
),

order_payments AS(

    SELECT *
    FROM {{ ref('fact_order_payments') }}
)

SELECT
    o.order_key,
    o.customer_key,
    o.order_status,
    o.order_purchase_date_key,
    o.delivery_duration_days,
    COALESCE(SUM(oi.item_price), 0)             AS total_order_value,
    COALESCE(SUM(oi.item_freight_value), 0)     AS total_freight_value,
    COALESCE(COUNT(oi.order_item_id), 0)        AS number_of_items,
    COALESCE(COUNT(DISTINCT op.payment_key), 0) AS payment_count,

    CASE 
        WHEN o.delivery_delay_days > 0 THEN TRUE
        ELSE  FALSE
    END AS is_delayed 

FROM orders o
LEFT JOIN order_items oi
    ON o.order_key = oi.order_key
LEFT JOIN order_payments op
    ON o.order_key = op.order_key

GROUP BY
    o.order_key,
    o.customer_key,
    o.order_status,
    o.order_purchase_date_key,
    o.delivery_duration_days,
    o.delivery_delay_days