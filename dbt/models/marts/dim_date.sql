WITH date_spine AS (

    SELECT
        generate_series(
            DATE '2016-01-01',
            DATE '2020-12-31',
            INTERVAL '1 day'
        )::date AS date
)

SELECT
    --surrogate date KEY
    TO_CHAR(date, 'YYYYMMDD')::INT AS date_key,
    date,
    EXTRACT(YEAR FROM date) as year,
    EXTRACT(QUARTER FROM date) as quarter,
    EXTRACT(MONTH FROM date) as month,
    TO_CHAR(date, 'Month') as month_name,
    EXTRACT(WEEK from date) as week_of_year,
    EXTRACT(DAY FROM date) as day_of_month,
    TO_CHAR(date, 'Day') as day_name,

    CASE
        WHEN EXTRACT(ISODOW FROM date) IN (6, 7) THEN TRUE
        ELSE FALSE
    END AS is_weekend

FROM date_spine
ORDER BY date