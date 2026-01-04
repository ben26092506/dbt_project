customer_dataset - Entity:

Info: Customer data including customer_id, customer_unique_id, zip_code
Grain: 1 row per customer_id
relevante Felder: cusotmer_id (PK), customer_unique_id, zip_code, city, state_code
Table Type: Dimension
Dimension Name: Customer
Reference in table:
Null-Values: 0
Shape: 99441, 5
Fields to be normalized: city (Abaira, Abare)

Star Schema - dim_customer:
customer_key (SK, PK)
customer_id (NK)
customer_unique_id (BK)
zip_code

optional
city
state_code

________________

geolocation_dataset - Entity:

Info: zip-prefix including latituge and longitude, city_name, state_code
Grain: 1 row per zip-prefix, geolocation_point
relevante Felder: zip_code_prefix, lat, lng
Table Type: Dimension
Dimension Name: zip_code_prefix
Reference in table: customer_dataset, sellers_dataset
Null-Values: 0
Shape: 1000163, 5
Fields to be normalized: city, latitude, longitude

Star Schema - dim_geoloaction:
geolaction_key (SK, PK)
zip_code_prefix (BK/NK)
latitude
longitude

optional:
city
state_code

________________

order_items_dataset - Beziehung:

Info: orders split for each item
Grain: 1 row per order_id, order_item
relevante Felder: order_id, order_item_id, product_id, seller_id, shipping_limit_date, price, freight_value
Table Type: Fact
Reference in table: 
Null-Values: 0
Shape: 112650, 7
Fields to be normalized: shipping_limit_date --> datetime

Star Schema - fact_order_items:
order_item_key (SK, PK)
order_key (FK)
product_key (FK)
seller_key (FK)
shipping_limit_date_key (FK)

-- Degenerate Dimensions
order_id
order_item

-- Measures
price
freight_value

________________

order_payments_dataset - Event:

Info: Payment per order
Grain: 1 payment per order
relevante Felder: order_id, payment_sequential, payment_type, payment_installments, payment_value
Table Type: Dimension
Reference in table: 
Null-Values: 0
Shape: 103886, 5
Fields to be normalized: 

Star Schema - fact_payments:
payment_key (SK, PK)
order_key (FK)
payment_type_key (FK)
payment_sequential
payment_installments
payment_value

-- dim_payment_type:
payments_type_key (PK)
payment_type

________________

order_reviews_dataset - Event:

Info: Review including timestamg, rating and order_id
Grain: 1 review per order
relevante Felder: review_id, order_id, review_score, review_creation_date, review_answer_timestamp
Table Type: 
Reference in table: 
Null-Values: review_comment_title = 87656, review_comment_message = 58247
Shape: 99224, 7
Fields to be normalized: 

Star Schema - fact_reviews:
review_key (SK, PK)
order_key (FK)
review_score
review_creation_date_key
review_answer_date_key
review_id (degenerate)

optional:
review_creation_date
review_answer_timestamp

________________

orders_dataset - Event:

Info: order_id inkl. Timestamps (purchase, delivery)
Grain: 1 order pro Zeile
relevante Felder: order_id, customer_id, order_status, order_purchase_timestamp, order_approved_at, order_delivered_carrier_date, order_delivered_customer_date, order_estimated_delivery_date
Table Type: Dimension
Reference in table: order_reviews_dataset, order_payments_dataset, order_items_dataset
Null-Values: order_approved_at = 160, order_delivered_carrier_date = 1703, order_delivered_customer_date = 2965
Shape: 99441, 8
Fields to be normalized: Timestamps als object gepseichert

Star Schema - dim_order:
order_key (SK, PK)
order_id (NK)
customer_key (FK)

order_status

-- RAW Timestamps
order_purchase_ts
order_approved_at_ts
order_delivered_carrier_date_ts
order_delivered_customer_date_ts
order_estimated_delivery_date_ts

-- Date keys
order_purchase_date_key (FK)
order_approved_date_key (FK)
order_delivered_carrier_date_key (FK)
order_delivered_customer_date_key (FK)
order_estimated_delivery_date_key (FK)

dim_date:
date_key (PK) --> NK of date dimension
date
year
quarter
month
month_name
week_of_year
day_of_month
day_of_month
day_name
is_weekend


________________

products_dataset - Entity:

Info: product_id inkl. category_name and dimensions
Grain: 1 product pro Zeile
relevante Felder: product_id, product_category_name, product_weight_g, product_length_cm, product_height_cm, product_width_cm
Table Type: Dimension
Reference in table: order_items_dataset
Null-Values: product_category_name = 610, product_name_length = 610, product_description_length = 610, product_photos_qty = 610
Shape: 32951, 9
Fields to be normalized: product_category_name, cols "product_name_length" and "product_description_length" instead od lenght

Star Schema - dim_product:
product_key (SK, PK)
product_id (NK)
product_category_name_key (FK)
product_weight_g

optional:
product_length_cm
product_height_cm
product_width_cm

________________

sellers_dataset - Entity

Info: seller_id inkl. geolocation info
Grain: 1 seller pro Zeile
relevante Felder: seller_id, seller_zip_code_prefix, seller_state
Table Type: Dimension
Reference in table: order_items_dataset
Null-Values:
Shape: 3095, 4
Fields to be normalized:

Star Schema - dim_seller:
seller_key (SG, PK)
seller_id (NK)
seller_prefix_code_prefix
seller_state

________________

product_category_name_translation - Entity:

Info: product categroy translations
Grain: 1 category pro Zeile
relevante Felder: product_category_name, product_category_name_english
Table Type: Dimension
Reference in table: products_dataset
Null-Values:
Shape: 71, 2
Fields to be normalized:

Star Schema - dim_product_category:
product_category_name_key (SK, PK)
product_category_name
product_category_name_english