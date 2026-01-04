WITH customers AS (

    SELECT
        customer_id,
        customer_unique_id,
        customer_zip_code_prefix,
        customer_city,
        customer_state
    FROM {{ ref('stg_customers') }}

),

-- for each zip_code there are mulitple lat, lon. AVG helps with deduplication
geolocation_deduplicated AS (

    SELECT
        geolocation_zip_code_prefix,
        AVG(geolocation_latitude) AS geo_latitude,
        AVG(geolocation_longitude) AS geo_longitude
    FROM {{ ref('stg_geolocation') }}
    GROUP BY geolocation_zip_code_prefix
)

SELECT
    {{ dbt_utils.generate_surrogate_key(['customer_id']) }} as customer_key,

    c.customer_id,
    c.customer_unique_id,
    c.customer_city,
    c.customer_state,
    g.geo_latitude,
    g.geo_longitude
    
FROM customers c
LEFT JOIN geolocation_deduplicated g 
    ON c.customer_zip_code_prefix = g.geolocation_zip_code_prefix