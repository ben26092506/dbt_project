WITH products AS(

    SELECT
        product_id,
        product_category_name,
        product_weight_g,
        product_length_cm,
        product_height_cm,
        product_width_cm
    
    FROM {{ ref('stg_products') }}
)


SELECT
    {{dbt_utils.generate_surrogate_key(['p.product_id'])}} AS product_key,
    p.product_id,
    c.product_category_key,
    p.product_weight_g,
    p.product_length_cm,
    p.product_height_cm,
    p.product_width_cm

FROM products p
LEFT JOIN {{ ref('dim_product_category_name_translation') }} c
    ON p.product_category_name = c.product_category_name


