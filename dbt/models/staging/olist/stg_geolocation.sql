WITH source_geolocation AS (

    SELECT
        geolocation_zip_code_prefix,

        CAST(geolocation_lat AS DOUBLE PRECISION) AS geolocation_latitude,
        CAST(geolocation_lng AS DOUBLE PRECISION) AS geolocation_longitude,

        geolocation_city,
        geolocation_state

    FROM {{ source('olist', 'olist_geolocation_dataset') }}

)
SELECT *
FROM source_geolocation