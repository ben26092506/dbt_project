Brazilian E-Commerce Analytics Engineering Project (dbt)
📌 Project Overview

This project builds a complete analytics warehouse for the Brazilian Olist
e-commerce dataset using **dbt** and **PostgreSQL**.

The goal is to transform raw transactional data into a clean **star schema**
with well-defined **dimensions**, **fact tables**, and **KPI marts** that are
ready for analytics, dashboards, and business decision-making.

The project focuses on:
- Correct data modeling and grain definition
- Robust data quality testing
- Business-oriented KPI design
- Clear documentation via dbt docs

- Tech Stack

Database: PostgreSQL

Transformation: dbt (v1.11)

Language: SQL + Jinja

Orchestration: dbt CLI

Documentation: dbt docs

Environment: Python virtual environment

Installed packages:

pip install dbt-postgres
dbt deps   # installs dbt_utils

🧱 Architecture

Raw Sources (CSV / Olist Dataset)
        ↓
Staging Models (stg_*)
        ↓
Dimensions (dim_*)
Facts (fact_*)
        ↓
KPI Marts (mart_*_kpis)

📂 Project Structure
dbt/
├── models/
│   ├── staging/
│   │   └── olist/
│   ├── marts/
│   │   ├── dimensions/
│   │   ├── facts/
│   │   └── kpi_marts/
│   ├── sources.yml
│   └── schema.yml
├── macros/
├── dbt_project.yml
├── packages.yml
└── README.md

Model Layers
Layer	Purpose
Sources	Raw Olist datasets
Staging	Light cleaning, renaming, type casting
Dimensions	Business entities (customers, products, dates, etc.)
Facts	Transactional events (orders, payments, items)
KPI Marts	Aggregated, analytics-ready business metrics

📊 Data Modeling Approach

This project follows a Star Schema design.

- Dimension Tables (1 row per entity)
Table	Grain
dim_customers	1 row = 1 customer
dim_orders	1 row = 1 order
dim_products	1 row = 1 product
dim_sellers	1 row = 1 seller
dim_date	1 row = 1 calendar date
dim_geolocation 1 row = 1 zip_code_prefix
dim_payment_type    1 row = 1 payment_type
- Fact Tables (Transactional)
Table	Grain
fact_order_items	1 row = 1 order item
fact_order_payments	1 row = 1 payment
fact_order_reviews	1 row = 1 review

- KPI Marts

KPI marts are pre-aggregated analytical tables built on top of facts and dimensions.

1️⃣ mart_order_kpis

Grain: 1 row = 1 order

Key Metrics:

Total order value

Freight cost

Number of items

Payment count

Delivery duration

Delivery delay flag

Use Case:
Order-level operational performance and logistics analysis.

2️⃣ mart_customer_kpis

Grain: 1 row = 1 customer

Key Metrics:

Number of orders

Total customer revenue

Average order value

Average delivery duration

Delayed order ratio

First / last order date

Use Case:
Customer segmentation, lifetime value, retention analysis.

3️⃣ mart_product_kpis

Grain: 1 row = 1 product

Key Metrics:

Items sold

Total revenue

Average item price

Delivery performance

Delay ratio

Use Case:
Product performance and catalog optimization.

✅ Data Quality & Testing

This project heavily emphasizes data quality.

Implemented tests include:

not_null

unique

relationships

accepted_values

dbt_utils.expression_is_true

Examples

Surrogate keys are always not_null and unique

Foreign keys always reference valid dimension keys

KPI values are constrained to valid ranges (e.g. ratios between 0 and 1)

Conditional logic for delivery durations based on order status

Edge cases handled explicitly:

Multiple payments per order

Multiple items per order

Missing timestamps

Customers with incomplete histories

🧠 Key Learnings & Aha Moments

Grain is everything
Most bugs came from mixing incompatible grains (e.g. joining payments into customer KPIs).

COUNT(DISTINCT) is not optional
Without it, joins can silently inflate metrics.

Payments and items multiply rows
They must be aggregated before joining into higher-level marts.

COALESCE and NULLIF are essential
They prevent division errors and failing tests while keeping logic explicit.

dbt tests catch logic bugs, not just data issues
Many errors were revealed only through failing tests.

📚 Documentation

dbt documentation is fully enabled.

Commands used:
dbt docs generate
dbt docs serve --port 8081


The docs include:

Full lineage graph

Column-level descriptions

Test visibility

Source-to-mart traceability

🚀 How to Run the Project
# activate venv
source .venv/bin/activate

# install dependencies
dbt deps

# run models
dbt run

# run tests
dbt test

# generate docs
dbt docs generate
dbt docs serve --port 8081

🎯 Project Goal

“This project shows how to take messy transactional data and turn it into a clean, testable analytics layer using dbt.
I focused on grain correctness, business-aligned KPIs, and data quality rather than just building tables.”

🔚 Final Notes

This project is intentionally analytics-focused, not dashboard-focused.
It is designed to demonstrate Analytics Engineering best practices, not BI tooling.