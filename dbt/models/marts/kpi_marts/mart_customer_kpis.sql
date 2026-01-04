WITH customers AS(

    SELECT *
    FROM {{ ref('dim_customers') }}
),

orders AS(

    SELECT *
    FROM {{ ref('dim_orders') }}
),

mart_order_kpis AS(

    SELECT *
    FROM {{ ref('mart_order_kpis')}}
)

SELECT
    c.customer_key,
    c.customer_id,
    COUNT(DISTINCT o.order_key)             AS number_of_orders,
    COALESCE(
        SUM(mo.total_order_value), 0) + COALESCE(SUM(mo.total_freight_value), 
        0
    )                                       AS total_customer_revenue,
    COALESCE(
        SUM(mo.total_order_value) / COUNT(DISTINCT o.order_key), 
        0
    )                                       AS avg_order_value,
    COALESCE(
        SUM(o.delivery_duration_days)::FLOAT / COUNT(DISTINCT o.order_key), 
        0
    )                                       AS avg_delivery_duration,
    COALESCE(SUM(CASE WHEN mo.is_delayed THEN 1 ELSE 0 END), 
        0
    )                                       AS delayed_orders_count,
    COALESCE(
        SUM(CASE WHEN mo.is_delayed THEN 1 ELSE 0 END)::FLOAT 
        / COUNT(DISTINCT o.order_key), 0)   AS delayed_orders_ratio,
    MIN(o.order_purchase_date_key)          AS first_order_date_key,
    MAX(o.order_purchase_date_key)          AS last_order_date_key

FROM customers c
LEFT JOIN orders o
    ON c.customer_key = o.customer_key
LEFT JOIN mart_order_kpis mo
    ON o.order_key = mo.order_key

GROUP BY
    c.customer_key,
    c.customer_id

