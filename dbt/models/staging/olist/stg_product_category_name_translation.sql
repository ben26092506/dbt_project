WITH source_product_category_name AS(

    SELECT
        product_category_name,
        product_category_name_english
    
    FROM{{ source('olist', 'product_category_name_translation') }}
)

SELECT *
FROM source_product_category_name