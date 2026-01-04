WITH payments AS(

    SELECT
        order_id,
        payment_sequential,
        payment_type,
        payment_installments,
        payment_value

    FROM {{ ref('stg_order_payments') }}
),

orders AS(

    SELECT
        order_key,
        order_id
    
    FROM {{ ref('dim_orders') }}
),

payment_type AS(

    SELECT
        payment_type_key,
        payment_type

    FROM {{ ref('dim_payment_type') }}
)

SELECT
    {{dbt_utils.generate_surrogate_key(['p.order_id', 'p.payment_sequential'])}} AS payment_key,
    o.order_key,
    pt.payment_type_key,
    p.payment_sequential,
    p.payment_installments,
    p.payment_value

FROM payments p
LEFT JOIN orders o
    ON p.order_id = o.order_id
LEFT JOIN payment_type pt
    ON p.payment_type = pt.payment_type
