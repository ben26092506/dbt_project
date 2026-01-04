WITH product_category_name AS(

    SELECT
        product_category_name,
        product_category_name_english
    
    FROM {{ref('stg_product_category_name_translation') }}
)

SELECT
    {{dbt_utils.generate_surrogate_key(['product_category_name'])}} AS product_category_key,
    product_category_name,
    product_category_name_english

FROM product_category_name