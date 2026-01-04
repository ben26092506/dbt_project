WITH product AS(

    SELECT *
    FROM {{ ref('dim_products') }}
),

order_items AS(

    SELECT *
    FROM {{ ref('fact_order_items') }}
),

mart_order_kpis AS(

    SELECT *
    FROM {{ ref('mart_order_kpis') }}
)

SELECT
    p.product_key,
    p.product_id,
    p.product_category_key,
    COUNT(DISTINCT oi.order_key)                    AS number_of_orders,
    COUNT(*)                                        AS number_items_sold,
    COALESCE(SUM(oi.item_price), 0)                 AS total_revenue,
    COALESCE (SUM(oi.item_freight_value), 0)        AS total_freight_value,
    COALESCE(AVG(oi.item_price), 0)                 AS avg_item_price,
    COALESCE(AVG(mo.delivery_duration_days), 0)     AS avg_delivery_duration_days,
    COALESCE(
        SUM(CASE WHEN mo.is_delayed THEN 1 ELSE 0 END), 
        0
    )                                               AS delayed_orders_count,
    COALESCE(
        SUM(CASE WHEN mo.is_delayed THEN 1 ELSE 0 END)::FLOAT 
        / NULLIF(COUNT(oi.order_key), 0), 
        0
     )                                              AS delayed_orders_ratio

FROM product p
LEFT JOIN order_items oi
    ON p.product_key = oi.product_key
LEFT JOIN mart_order_kpis mo
    ON oi.order_key = mo.order_key

GROUP BY
    p.product_key,
    p.product_id,
    p.product_category_key


