WITH source_sellers AS(

    SELECT
        seller_id,
        seller_zip_code_prefix,
        seller_city,
        seller_state

    FROM {{ source('olist', 'olist_sellers_dataset') }}
)

SELECT *
FROM source_sellers