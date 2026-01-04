WITH order_reviews AS(

    SELECT
        review_id,
        order_id,
        review_score,
        review_comment_title,
        review_comment_message,
        review_creation_date_ts,
        review_answer_ts
    
    FROM {{ ref('stg_order_reviews') }}
),


orders AS(

    SELECT
        order_key,
        order_id
    
    FROM {{ ref('dim_orders') }}
)

SELECT
    {{dbt_utils.generate_surrogate_key(['r.review_id', 'r.order_id'])}} AS review_key,
    o.order_key,
    r.review_score,
    TO_CHAR(r.review_creation_date_ts::date, 'YYYYMMDD')::INT AS review_creation_date_key,
    TO_CHAR(r.review_answer_ts::date, 'YYYYMMDD')::INT AS review_answer_key,
    review_id

FROM order_reviews r
LEFT JOIN orders o
    ON r.order_id = o.order_id
