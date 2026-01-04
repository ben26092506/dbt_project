WITH source_orders AS (

    SELECT
        -- business keys
        order_id,
        customer_id,
        -- status
        order_status,
        -- timestamps
        CAST(order_purchase_timestamp AS TIMESTAMP) AS order_purchase_ts,
        CAST(order_approved_at AS TIMESTAMP) AS order_approved_at_ts,
        CAST(order_delivered_carrier_date AS TIMESTAMP) AS order_delivered_carrier_ts,
        CAST(order_delivered_customer_date AS TIMESTAMP) AS order_delivered_customer_ts,
        CAST(order_estimated_delivery_date AS TIMESTAMP) AS order_estimated_delivery_ts
    FROM {{ source('olist', 'olist_orders_dataset') }}

)

SELECT *
FROM source_orders