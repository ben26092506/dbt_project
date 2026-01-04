WITH source_order_items AS(

    SELECT
        order_id,
        order_item_id,
        product_id,
        seller_id,
        CAST(shipping_limit_date AS TIMESTAMP) AS shipping_limit_date_ts,
        price,
        freight_value

    FROM {{ source('olist', 'olist_order_items_dataset') }}
)

SELECT *
FROM source_order_items