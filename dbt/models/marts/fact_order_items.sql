WITH order_items AS(

    SELECT
        order_id,
        order_item_id,
        product_id,
        seller_id,
        shipping_limit_date_ts,
        price,
        freight_value
    
    FROM {{ ref('stg_order_items') }}
),

orders AS(

    SELECT
        order_key,
        order_id

    FROM {{ ref('dim_orders') }}

),

sellers AS(

    SELECT
        seller_key,
        seller_id
    
    FROM {{ ref('dim_sellers') }}
),

products AS(

    SELECT
        product_key,
        product_id
    
    FROM {{ ref('dim_products') }}
)

SELECT
    {{dbt_utils.generate_surrogate_key(['oi.order_id','oi.order_item_id'])}} AS order_items_key,
    o.order_key,
    p.product_key,
    s.seller_key,
    TO_CHAR(oi.shipping_limit_date_ts::date, 'YYYYMMDD')::INT AS shipping_limit_date_key,
    oi.order_id,
    oi.order_item_id,
    oi.price AS item_price,
    oi.freight_value AS item_freight_value

FROM order_items oi
LEFT JOIN orders o
    ON oi.order_id = o.order_id
LEFT JOIN products p
    ON oi.product_id = p.product_id
LEFT JOIN sellers s
    ON oi.seller_id = s.seller_id
