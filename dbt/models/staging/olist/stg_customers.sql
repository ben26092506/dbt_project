WITH source_customers AS(

    SELECT
        -- business keys
        customer_id, 
        customer_unique_id, 
        customer_zip_code_prefix, 
        customer_city,
        customer_state

    FROM {{ source('olist', 'olist_customers_dataset') }}
)

SELECT *
FROM source_customers