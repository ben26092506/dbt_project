WITH geolocation AS(

    SELECT
        geolocation_zip_code_prefix AS zip_code_prefix,
        AVG(geolocation_latitude) AS latitude,
        AVG(geolocation_longitude) AS longitude,
        MIN(geolocation_city) AS city,
        MIN(geolocation_state) AS state_code

    FROM {{ ref('stg_geolocation')}}
    GROUP BY zip_code_prefix
)

SELECT
    {{dbt_utils.generate_surrogate_key(['zip_code_prefix'])}} AS geolocation_key,
    zip_code_prefix,
    latitude,
    longitude,
    city,
    state_code
    
FROM geolocation