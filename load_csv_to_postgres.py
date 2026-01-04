Script started on 2025-12-30 07:44:56+01:00 [TERM="xterm-256color" TTY="/dev/pts/11" COLUMNS="213" LINES="20"]
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ ^C[?2004l[?2004h[?2004l
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ /home/ben/brazilian_e-commerce/.venv/bin/python /home/ben/brazilian_e-commerce/scripts/load_csv_to_postgres.py
[?2004lLoading product_category_name_translation.csv into raw.product_category_name_translation
Loading olist_customers_dataset.csv into raw.olist_customers_dataset
Traceback (most recent call last):
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1967, in _exec_single_context
    self.dialect.do_execute(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/default.py", line 952, in do_execute
    cursor.execute(statement, parameters)
psycopg2.errors.DependentObjectsStillExist: cannot drop table raw.olist_customers_dataset because other objects depend on it
DETAIL:  view analytics_staging.stg_customers depends on table raw.olist_customers_dataset
HINT:  Use DROP ... CASCADE to drop the dependent objects too.


The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/ben/brazilian_e-commerce/scripts/load_csv_to_postgres.py", line 35, in <module>
    df.to_sql(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/util/_decorators.py", line 333, in wrapper
    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/core/generic.py", line 3109, in to_sql
    return sql.to_sql(
           ^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 844, in to_sql
    return pandas_sql.to_sql(
           ^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 2020, in to_sql
    table = self.prep_table(
            ^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 1924, in prep_table
    table.create()
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 990, in create
    self.pd_sql.drop_table(self.name, self.schema)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 2075, in drop_table
    self.get_table(table_name, schema).drop(bind=self.con)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/schema.py", line 1300, in drop
    bind._run_ddl_visitor(ddl.SchemaDropper, self, checkfirst=checkfirst)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 2467, in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py", line 661, in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 1209, in visit_table
    DropTable(table)._invoke_with(self.connection)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 321, in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1419, in execute
    return meth(
           ^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 187, in _execute_on_connection
    return connection._execute_ddl(
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1530, in _execute_ddl
    ret = self._execute_context(
          ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1846, in _execute_context
    return self._exec_single_context(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1986, in _exec_single_context
    self._handle_dbapi_exception(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 2363, in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1967, in _exec_single_context
    self.dialect.do_execute(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/default.py", line 952, in do_execute
    cursor.execute(statement, parameters)
sqlalchemy.exc.InternalError: (psycopg2.errors.DependentObjectsStillExist) cannot drop table raw.olist_customers_dataset because other objects depend on it
DETAIL:  view analytics_staging.stg_customers depends on table raw.olist_customers_dataset
HINT:  Use DROP ... CASCADE to drop the dependent objects too.

[SQL: 
DROP TABLE raw.olist_customers_dataset]
(Background on this error at: https://sqlalche.me/e/20/2j85)
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ ^C[?2004l[?2004h[?2004l
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ /home/ben/brazilian_e-commerce/.venv/bin/python /home/ben/brazilian_e-commerce/scripts/load_csv_to_postgres.py
[?2004lLoading product_category_name_translation.csv into raw.product_category_name_translation
Loading olist_customers_dataset.csv into raw.olist_customers_dataset
Traceback (most recent call last):
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1967, in _exec_single_context
    self.dialect.do_execute(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/default.py", line 952, in do_execute
    cursor.execute(statement, parameters)
psycopg2.errors.DependentObjectsStillExist: cannot drop table raw.olist_customers_dataset because other objects depend on it
DETAIL:  view analytics_staging.stg_customers depends on table raw.olist_customers_dataset
HINT:  Use DROP ... CASCADE to drop the dependent objects too.


The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/ben/brazilian_e-commerce/scripts/load_csv_to_postgres.py", line 35, in <module>
    df.to_sql(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/util/_decorators.py", line 333, in wrapper
    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/core/generic.py", line 3109, in to_sql
    return sql.to_sql(
           ^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 844, in to_sql
    return pandas_sql.to_sql(
           ^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 2020, in to_sql
    table = self.prep_table(
            ^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 1924, in prep_table
    table.create()
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 990, in create
    self.pd_sql.drop_table(self.name, self.schema)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 2075, in drop_table
    self.get_table(table_name, schema).drop(bind=self.con)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/schema.py", line 1300, in drop
    bind._run_ddl_visitor(ddl.SchemaDropper, self, checkfirst=checkfirst)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 2467, in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py", line 661, in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 1209, in visit_table
    DropTable(table)._invoke_with(self.connection)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 321, in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1419, in execute
    return meth(
           ^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 187, in _execute_on_connection
    return connection._execute_ddl(
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1530, in _execute_ddl
    ret = self._execute_context(
          ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1846, in _execute_context
    return self._exec_single_context(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1986, in _exec_single_context
    self._handle_dbapi_exception(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 2363, in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1967, in _exec_single_context
    self.dialect.do_execute(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/default.py", line 952, in do_execute
    cursor.execute(statement, parameters)
sqlalchemy.exc.InternalError: (psycopg2.errors.DependentObjectsStillExist) cannot drop table raw.olist_customers_dataset because other objects depend on it
DETAIL:  view analytics_staging.stg_customers depends on table raw.olist_customers_dataset
HINT:  Use DROP ... CASCADE to drop the dependent objects too.

[SQL: 
DROP TABLE raw.olist_customers_dataset]
(Background on this error at: https://sqlalche.me/e/20/2j85)
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ ^C[?2004l[?2004h[?2004l
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ /home/ben/brazilian_e-commerce/.venv/bin/python /home/ben/brazilian_e-commerce/scripts/load_csv_to_postgres.py
[?2004lLoading product_category_name_translation.csv into raw.product_category_name_translation
Loading olist_customers_dataset.csv into raw.olist_customers_dataset
Traceback (most recent call last):
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1967, in _exec_single_context
    self.dialect.do_execute(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/default.py", line 952, in do_execute
    cursor.execute(statement, parameters)
psycopg2.errors.DependentObjectsStillExist: cannot drop table raw.olist_customers_dataset because other objects depend on it
DETAIL:  view analytics_staging.stg_customers depends on table raw.olist_customers_dataset
HINT:  Use DROP ... CASCADE to drop the dependent objects too.


The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "/home/ben/brazilian_e-commerce/scripts/load_csv_to_postgres.py", line 35, in <module>
    df.to_sql(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/util/_decorators.py", line 333, in wrapper
    return func(*args, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/core/generic.py", line 3109, in to_sql
    return sql.to_sql(
           ^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 844, in to_sql
    return pandas_sql.to_sql(
           ^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 2020, in to_sql
    table = self.prep_table(
            ^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 1924, in prep_table
    table.create()
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 990, in create
    self.pd_sql.drop_table(self.name, self.schema)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/pandas/io/sql.py", line 2075, in drop_table
    self.get_table(table_name, schema).drop(bind=self.con)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/schema.py", line 1300, in drop
    bind._run_ddl_visitor(ddl.SchemaDropper, self, checkfirst=checkfirst)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 2467, in _run_ddl_visitor
    ).traverse_single(element)
      ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/visitors.py", line 661, in traverse_single
    return meth(obj, **kw)
           ^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 1209, in visit_table
    DropTable(table)._invoke_with(self.connection)
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 321, in _invoke_with
    return bind.execute(self)
           ^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1419, in execute
    return meth(
           ^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/sql/ddl.py", line 187, in _execute_on_connection
    return connection._execute_ddl(
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1530, in _execute_ddl
    ret = self._execute_context(
          ^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1846, in _execute_context
    return self._exec_single_context(
           ^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1986, in _exec_single_context
    self._handle_dbapi_exception(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 2363, in _handle_dbapi_exception
    raise sqlalchemy_exception.with_traceback(exc_info[2]) from e
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/base.py", line 1967, in _exec_single_context
    self.dialect.do_execute(
  File "/home/ben/brazilian_e-commerce/.venv/lib/python3.12/site-packages/sqlalchemy/engine/default.py", line 952, in do_execute
    cursor.execute(statement, parameters)
sqlalchemy.exc.InternalError: (psycopg2.errors.DependentObjectsStillExist) cannot drop table raw.olist_customers_dataset because other objects depend on it
DETAIL:  view analytics_staging.stg_customers depends on table raw.olist_customers_dataset
HINT:  Use DROP ... CASCADE to drop the dependent objects too.

[SQL: 
DROP TABLE raw.olist_customers_dataset]
(Background on this error at: https://sqlalche.me/e/20/2j85)
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ ^C[?2004l[?2004h[?2004l
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ /home/ben/brazilian_e-commerce/.venv/bin/python /home/ben/brazilian_e-commerce/scripts/load_csv_to_postgres.py
[?2004lLoading product_category_name_translation.csv into raw.product_category_name_translation
Loading olist_customers_dataset.csv into raw.olist_customers_dataset
Loading olist_sellers_dataset.csv into raw.olist_sellers_dataset
Loading olist_order_items_dataset.csv into raw.olist_order_items_dataset
Loading olist_products_dataset.csv into raw.olist_products_dataset
Loading olist_orders_dataset.csv into raw.olist_orders_dataset
Loading olist_order_reviews_dataset.csv into raw.olist_order_reviews_dataset
Loading olist_geolocation_dataset.csv into raw.olist_geolocation_dataset
Loading olist_order_payments_dataset.csv into raw.olist_order_payments_dataset
All CSVs loaded successfully
[?2004h]0;ben@Ben: ~/brazilian_e-commerce[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce[00m$ cd dbt
[?2004l[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_date
[?2004l[0m07:00:36  Running with dbt=1.11.2
[0m07:00:36  Registered adapter: postgres=1.10.0
[0m07:00:37  Found 6 models, 9 sources, 579 macros
[0m07:00:37  
[0m07:00:37  Concurrency: 4 threads (target='dev')
[0m07:00:37  
[0m07:00:37  1 of 1 START sql table model analytics_marts.dim_date .......................... [RUN]
[0m07:00:37  1 of 1 ERROR creating sql table model analytics_marts.dim_date ................. [[31mERROR[0m in 0.10s]
[0m07:00:37  
[0m07:00:37  Finished running 1 table model in 0 hours 0 minutes and 0.41 seconds (0.41s).
[0m07:00:38  
[0m07:00:38  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m07:00:38  
[0m07:00:38  [31mFailure in model dim_date (dbt/models/marts/dim_date.sql)[0m
[0m07:00:38    Database Error in model dim_date (dbt/models/marts/dim_date.sql)
  syntax error at or near "CASE"
  LINE 37:     CASE
               ^
  compiled code at target/run/brazilian_ecommerce/dbt/models/marts/dim_date.sql
[0m07:00:38  
[0m07:00:38    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/dim_date.sql
[0m07:00:38  
[0m07:00:38  Done. PASS=0 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=1
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_date
[?2004l[0m07:14:27  Running with dbt=1.11.2
[0m07:14:27  Registered adapter: postgres=1.10.0
[0m07:14:28  Found 6 models, 9 sources, 579 macros
[0m07:14:28  
[0m07:14:28  Concurrency: 4 threads (target='dev')
[0m07:14:28  
[0m07:14:28  1 of 1 START sql table model analytics_marts.dim_date .......................... [RUN]
[0m07:14:28  1 of 1 ERROR creating sql table model analytics_marts.dim_date ................. [[31mERROR[0m in 0.12s]
[0m07:14:28  
[0m07:14:28  Finished running 1 table model in 0 hours 0 minutes and 0.33 seconds (0.33s).
[0m07:14:29  
[0m07:14:29  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m07:14:29  
[0m07:14:29  [31mFailure in model dim_date (dbt/models/marts/dim_date.sql)[0m
[0m07:14:29    Database Error in model dim_date (dbt/models/marts/dim_date.sql)
  syntax error at or near ";"
  LINE 43: ORDER BY date;
                        ^
  compiled code at target/run/brazilian_ecommerce/dbt/models/marts/dim_date.sql
[0m07:14:29  
[0m07:14:29    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/dim_date.sql
[0m07:14:29  
[0m07:14:29  Done. PASS=0 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=1
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_date
[?2004l[0m07:14:51  Running with dbt=1.11.2
[0m07:14:52  Registered adapter: postgres=1.10.0
[0m07:14:52  Found 6 models, 9 sources, 579 macros
[0m07:14:52  
[0m07:14:52  Concurrency: 4 threads (target='dev')
[0m07:14:52  
[0m07:14:52  1 of 1 START sql table model analytics_marts.dim_date .......................... [RUN]
[0m07:14:53  1 of 1 OK created sql table model analytics_marts.dim_date ..................... [[32mSELECT 1096[0m in 0.27s]
[0m07:14:53  
[0m07:14:53  Finished running 1 table model in 0 hours 0 minutes and 0.46 seconds (0.46s).
[0m07:14:53  
[0m07:14:53  [32mCompleted successfully[0m
[0m07:14:53  
[0m07:14:53  Done. PASS=1 WARN=0 ERROR=0 SKIP=0 NO-OP=0 TOTAL=1
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select do[Kim_orders
[?2004l[0m07:18:44  Running with dbt=1.11.2
[0m07:18:44  Registered adapter: postgres=1.10.0
[0m07:18:44  Found 6 models, 9 sources, 579 macros
[0m07:18:44  
[0m07:18:44  Concurrency: 4 threads (target='dev')
[0m07:18:44  
[0m07:18:44  1 of 1 START sql table model analytics_marts.dim_orders ........................ [RUN]
[0m07:18:45  1 of 1 ERROR creating sql table model analytics_marts.dim_orders ............... [[31mERROR[0m in 0.13s]
[0m07:18:45  
[0m07:18:45  Finished running 1 table model in 0 hours 0 minutes and 0.32 seconds (0.32s).
[0m07:18:45  
[0m07:18:45  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m07:18:45  
[0m07:18:45  [31mFailure in model dim_orders (dbt/models/marts/dim_orders.sql)[0m
[0m07:18:45    Database Error in model dim_orders (dbt/models/marts/dim_orders.sql)
  column "order_delivered_carrier_date_ts" does not exist
  LINE 20:         order_delivered_carrier_date_ts,
                   ^
  compiled code at target/run/brazilian_ecommerce/dbt/models/marts/dim_orders.sql
[0m07:18:45  
[0m07:18:45    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/dim_orders.sql
[0m07:18:45  
[0m07:18:45  Done. PASS=0 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=1
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ di[Kbt run --select dim_od[Krders
[?2004l[0m07:20:41  Running with dbt=1.11.2
[0m07:20:41  Registered adapter: postgres=1.10.0
[0m07:20:42  Found 6 models, 9 sources, 579 macros
[0m07:20:42  
[0m07:20:42  Concurrency: 4 threads (target='dev')
[0m07:20:42  
[0m07:20:42  1 of 1 START sql table model analytics_marts.dim_orders ........................ [RUN]
[0m07:22:22  1 of 1 OK created sql table model analytics_marts.dim_orders ................... [[32mSELECT 15083733[0m in 99.61s]
[0m07:22:22  
[0m07:22:22  Finished running 1 table model in 0 hours 1 minutes and 39.79 seconds (99.79s).
[0m07:22:22  
[0m07:22:22  [32mCompleted successfully[0m
[0m07:22:22  
[0m07:22:22  Done. PASS=1 WARN=0 ERROR=0 SKIP=0 NO-OP=0 TOTAL=1
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt test --select stg_customers
[?2004l[0m08:01:17  Running with dbt=1.11.2
[0m08:01:17  Registered adapter: postgres=1.10.0
[0m08:01:17  Encountered an error:
Parsing Error
  Error reading brazilian_ecommerce: staging/olist/schema.yml - Runtime Error
    Syntax error near line 3
    ------------------------------
    1  | version 2
    2  | 
    3  | models:
    4  |   - name: stg_customers
    5  |     description: "Staging view for Olist customers. One row per customer_id, cleaned and renamed."
    6  | 
    
    Raw Error:
    ------------------------------
    mapping values are not allowed in this context
      in "<unicode string>", line 3, column 7
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt test --select stg_custoemrs[K[K[K[Kmers
[?2004l[0m08:03:14  Running with dbt=1.11.2
[0m08:03:15  Registered adapter: postgres=1.10.0
[0m08:03:15  Encountered an error:
Parsing Error
  Error reading brazilian_ecommerce: staging/olist/schema.yml - Runtime Error
    Syntax error near line 3
    ------------------------------
    1  | version 2
    2  | 
    3  | models:
    4  |   - name: stg_customers
    5  |     description: "Staging view for Olist customers. One row per customer_id, cleaned and renamed."
    6  | 
    
    Raw Error:
    ------------------------------
    mapping values are not allowed in this context
      in "<unicode string>", line 3, column 7
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt test --select stg_customers
[?2004l[0m08:03:41  Running with dbt=1.11.2
[0m08:03:41  Registered adapter: postgres=1.10.0
[0m08:03:42  Found 6 models, 5 data tests, 9 sources, 579 macros
[0m08:03:42  
[0m08:03:42  Concurrency: 4 threads (target='dev')
[0m08:03:42  
[0m08:03:42  1 of 5 START test not_null_stg_customers_customer_id ........................... [RUN]
[0m08:03:42  2 of 5 START test not_null_stg_customers_customer_state ........................ [RUN]
[0m08:03:42  3 of 5 START test not_null_stg_customers_customer_unique_id .................... [RUN]
[0m08:03:42  4 of 5 START test not_null_stg_customers_customer_zip_code_prefix .............. [RUN]
[0m08:03:42  1 of 5 PASS not_null_stg_customers_customer_id ................................. [[32mPASS[0m in 0.16s]
[0m08:03:42  3 of 5 PASS not_null_stg_customers_customer_unique_id .......................... [[32mPASS[0m in 0.15s]
[0m08:03:42  4 of 5 PASS not_null_stg_customers_customer_zip_code_prefix .................... [[32mPASS[0m in 0.15s]
[0m08:03:42  2 of 5 PASS not_null_stg_customers_customer_state .............................. [[32mPASS[0m in 0.16s]
[0m08:03:42  5 of 5 START test unique_stg_customers_customer_id ............................. [RUN]
[0m08:03:42  5 of 5 PASS unique_stg_customers_customer_id ................................... [[32mPASS[0m in 0.13s]
[0m08:03:42  
[0m08:03:42  Finished running 5 data tests in 0 hours 0 minutes and 0.54 seconds (0.54s).
[0m08:03:42  
[0m08:03:42  [32mCompleted successfully[0m
[0m08:03:42  
[0m08:03:42  Done. PASS=5 WARN=0 ERROR=0 SKIP=0 NO-OP=0 TOTAL=5
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt test --select dim_customers
[?2004l[0m08:34:07  Running with dbt=1.11.2
[0m08:34:08  Registered adapter: postgres=1.10.0
[0m08:34:09  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m08:34:09  
[0m08:34:09  Concurrency: 4 threads (target='dev')
[0m08:34:09  
[0m08:34:09  1 of 5 START test not_null_dim_customers_customer_id ........................... [RUN]
[0m08:34:09  2 of 5 START test not_null_dim_customers_customer_key .......................... [RUN]
[0m08:34:09  3 of 5 START test not_null_dim_customers_customer_unique_id .................... [RUN]
[0m08:34:09  4 of 5 START test unique_dim_customers_customer_id ............................. [RUN]
[0m08:34:11  1 of 5 PASS not_null_dim_customers_customer_id ................................. [[32mPASS[0m in 2.23s]
[0m08:34:11  2 of 5 PASS not_null_dim_customers_customer_key ................................ [[32mPASS[0m in 2.23s]
[0m08:34:11  3 of 5 PASS not_null_dim_customers_customer_unique_id .......................... [[32mPASS[0m in 2.23s]
[0m08:34:11  5 of 5 START test unique_dim_customers_customer_key ............................ [RUN]
[0m08:34:12  4 of 5 FAIL 98976 unique_dim_customers_customer_id ............................. [[31mFAIL 98976[0m in 3.49s]
[0m08:34:13  5 of 5 FAIL 98976 unique_dim_customers_customer_key ............................ [[31mFAIL 98976[0m in 1.77s]
[0m08:34:13  
[0m08:34:13  Finished running 5 data tests in 0 hours 0 minutes and 4.17 seconds (4.17s).
[0m08:34:13  
[0m08:34:13  [31mCompleted with 2 errors, 0 partial successes, and 0 warnings:[0m
[0m08:34:13  
[0m08:34:13  [31mFailure in test unique_dim_customers_customer_id (dbt/models/marts/schema.yml)[0m
[0m08:34:13    Got 98976 results, configured to fail if != 0
[0m08:34:13  
[0m08:34:13    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/unique_dim_customers_customer_id.sql
[0m08:34:13  
[0m08:34:13  [31mFailure in test unique_dim_customers_customer_key (dbt/models/marts/schema.yml)[0m
[0m08:34:13    Got 98976 results, configured to fail if != 0
[0m08:34:13  
[0m08:34:13    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/unique_dim_customers_customer_key.sql
[0m08:34:13  
[0m08:34:13  Done. PASS=3 WARN=0 ERROR=2 SKIP=0 NO-OP=0 TOTAL=5
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ [K]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ [K]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ ^C[?2004l[?2004h[?2004l
[?2004h]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ source /home/ben/brazilian_e-commerce/.venv/bin/activate
[?2004l[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run[K[K[Ktest --select do[Kim_cusotmers[K[K[K[K[K[Kti[Komers
[?2004l[0m12:57:30  Running with dbt=1.11.2
[0m12:57:30  Registered adapter: postgres=1.10.0
[0m12:57:31  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m12:57:31  
[0m12:57:31  Concurrency: 4 threads (target='dev')
[0m12:57:31  
[0m12:57:31  1 of 5 START test not_null_dim_customers_customer_id ........................... [RUN]
[0m12:57:31  2 of 5 START test not_null_dim_customers_customer_key .......................... [RUN]
[0m12:57:31  3 of 5 START test not_null_dim_customers_customer_unique_id .................... [RUN]
[0m12:57:31  4 of 5 START test unique_dim_customers_customer_id ............................. [RUN]
[0m12:57:33  2 of 5 PASS not_null_dim_customers_customer_key ................................ [[32mPASS[0m in 1.31s]
[0m12:57:33  3 of 5 PASS not_null_dim_customers_customer_unique_id .......................... [[32mPASS[0m in 1.32s]
[0m12:57:33  1 of 5 PASS not_null_dim_customers_customer_id ................................. [[32mPASS[0m in 1.32s]
[0m12:57:33  5 of 5 START test unique_dim_customers_customer_key ............................ [RUN]
[0m12:57:34  5 of 5 FAIL 98976 unique_dim_customers_customer_key ............................ [[31mFAIL 98976[0m in 1.77s]
[0m12:57:35  4 of 5 FAIL 98976 unique_dim_customers_customer_id ............................. [[31mFAIL 98976[0m in 3.16s]
[0m12:57:35  
[0m12:57:35  Finished running 5 data tests in 0 hours 0 minutes and 3.33 seconds (3.33s).
[0m12:57:35  
[0m12:57:35  [31mCompleted with 2 errors, 0 partial successes, and 0 warnings:[0m
[0m12:57:35  
[0m12:57:35  [31mFailure in test unique_dim_customers_customer_key (dbt/models/marts/schema.yml)[0m
[0m12:57:35    Got 98976 results, configured to fail if != 0
[0m12:57:35  
[0m12:57:35    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/unique_dim_customers_customer_key.sql
[0m12:57:35  
[0m12:57:35  [31mFailure in test unique_dim_customers_customer_id (dbt/models/marts/schema.yml)[0m
[0m12:57:35    Got 98976 results, configured to fail if != 0
[0m12:57:35  
[0m12:57:35    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/unique_dim_customers_customer_id.sql
[0m12:57:35  
[0m12:57:35  Done. PASS=3 WARN=0 ERROR=2 SKIP=0 NO-OP=0 TOTAL=5
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_costomers
[?2004l[0m13:02:33  Running with dbt=1.11.2
[0m13:02:33  Registered adapter: postgres=1.10.0
[0m13:02:34  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:02:34  The selection criterion 'dim_costomers' does not match any enabled nodes
[0m13:02:34  Nothing to do. Try checking your model configs and model specification args
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_customers
[?2004l[0m13:02:59  Running with dbt=1.11.2
[0m13:03:00  Registered adapter: postgres=1.10.0
[0m13:03:00  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:03:00  
[0m13:03:00  Concurrency: 4 threads (target='dev')
[0m13:03:00  
[0m13:03:00  1 of 1 START sql table model analytics_marts.dim_customers ..................... [RUN]
[0m13:03:00  1 of 1 ERROR creating sql table model analytics_marts.dim_customers ............ [[31mERROR[0m in 0.10s]
[0m13:03:00  
[0m13:03:00  Finished running 1 table model in 0 hours 0 minutes and 0.29 seconds (0.29s).
[0m13:03:00  
[0m13:03:00  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m13:03:00  
[0m13:03:00  [31mFailure in model dim_customers (dbt/models/marts/dim_customers.sql)[0m
[0m13:03:00    Database Error in model dim_customers (dbt/models/marts/dim_customers.sql)
  column "stg_geolocation.geolocation_city" must appear in the GROUP BY clause or be used in an aggregate function
  LINE 31:         geolocation_city AS geo_city,
                   ^
  compiled code at target/run/brazilian_ecommerce/dbt/models/marts/dim_customers.sql
[0m13:03:00  
[0m13:03:00    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/dim_customers.sql
[0m13:03:00  
[0m13:03:00  Done. PASS=0 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=1
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_customers
[?2004l[0m13:04:34  Running with dbt=1.11.2
[0m13:04:34  Registered adapter: postgres=1.10.0
[0m13:04:35  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:04:35  
[0m13:04:35  Concurrency: 4 threads (target='dev')
[0m13:04:35  
[0m13:04:35  1 of 1 START sql table model analytics_marts.dim_customers ..................... [RUN]
[0m13:04:35  1 of 1 ERROR creating sql table model analytics_marts.dim_customers ............ [[31mERROR[0m in 0.10s]
[0m13:04:35  
[0m13:04:35  Finished running 1 table model in 0 hours 0 minutes and 0.29 seconds (0.29s).
[0m13:04:35  
[0m13:04:35  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m13:04:35  
[0m13:04:35  [31mFailure in model dim_customers (dbt/models/marts/dim_customers.sql)[0m
[0m13:04:35    Database Error in model dim_customers (dbt/models/marts/dim_customers.sql)
  column "stg_geolocation.geolocation_city" must appear in the GROUP BY clause or be used in an aggregate function
  LINE 31:         geolocation_city AS geo_city,
                   ^
  compiled code at target/run/brazilian_ecommerce/dbt/models/marts/dim_customers.sql
[0m13:04:35  
[0m13:04:35    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/dim_customers.sql
[0m13:04:35  
[0m13:04:35  Done. PASS=0 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=1
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt test -s[K-select dim_custoemrs[K[K[K[Kmers
[?2004l[0m13:05:18  Running with dbt=1.11.2
[0m13:05:19  Registered adapter: postgres=1.10.0
[0m13:05:19  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:05:19  
[0m13:05:19  Concurrency: 4 threads (target='dev')
[0m13:05:19  
[0m13:05:19  1 of 5 START test not_null_dim_customers_customer_id ........................... [RUN]
[0m13:05:19  2 of 5 START test not_null_dim_customers_customer_key .......................... [RUN]
[0m13:05:19  3 of 5 START test not_null_dim_customers_customer_unique_id .................... [RUN]
[0m13:05:19  4 of 5 START test unique_dim_customers_customer_id ............................. [RUN]
[0m13:05:20  2 of 5 PASS not_null_dim_customers_customer_key ................................ [[32mPASS[0m in 1.13s]
[0m13:05:20  5 of 5 START test unique_dim_customers_customer_key ............................ [RUN]
[0m13:05:20  1 of 5 PASS not_null_dim_customers_customer_id ................................. [[32mPASS[0m in 1.15s]
[0m13:05:20  3 of 5 PASS not_null_dim_customers_customer_unique_id .......................... [[32mPASS[0m in 1.16s]
[0m13:05:22  5 of 5 FAIL 98976 unique_dim_customers_customer_key ............................ [[31mFAIL 98976[0m in 1.89s]
[0m13:05:23  4 of 5 FAIL 98976 unique_dim_customers_customer_id ............................. [[31mFAIL 98976[0m in 3.22s]
[0m13:05:23  
[0m13:05:23  Finished running 5 data tests in 0 hours 0 minutes and 3.40 seconds (3.40s).
[0m13:05:23  
[0m13:05:23  [31mCompleted with 2 errors, 0 partial successes, and 0 warnings:[0m
[0m13:05:23  
[0m13:05:23  [31mFailure in test unique_dim_customers_customer_key (dbt/models/marts/schema.yml)[0m
[0m13:05:23    Got 98976 results, configured to fail if != 0
[0m13:05:23  
[0m13:05:23    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/unique_dim_customers_customer_key.sql
[0m13:05:23  
[0m13:05:23  [31mFailure in test unique_dim_customers_customer_id (dbt/models/marts/schema.yml)[0m
[0m13:05:23    Got 98976 results, configured to fail if != 0
[0m13:05:23  
[0m13:05:23    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/unique_dim_customers_customer_id.sql
[0m13:05:23  
[0m13:05:23  Done. PASS=3 WARN=0 ERROR=2 SKIP=0 NO-OP=0 TOTAL=5
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run[K[K[Ktest --select dim_customers
[?2004l[0m13:19:57  Running with dbt=1.11.2
[0m13:19:58  Registered adapter: postgres=1.10.0
[0m13:19:59  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:19:59  
[0m13:19:59  Concurrency: 4 threads (target='dev')
[0m13:19:59  
[0m13:19:59  1 of 5 START test not_null_dim_customers_customer_id ........................... [RUN]
[0m13:19:59  2 of 5 START test not_null_dim_customers_customer_key .......................... [RUN]
[0m13:19:59  3 of 5 START test not_null_dim_customers_customer_unique_id .................... [RUN]
[0m13:19:59  4 of 5 START test unique_dim_customers_customer_id ............................. [RUN]
[0m13:20:00  1 of 5 PASS not_null_dim_customers_customer_id ................................. [[32mPASS[0m in 1.20s]
[0m13:20:00  2 of 5 PASS not_null_dim_customers_customer_key ................................ [[32mPASS[0m in 1.20s]
[0m13:20:00  5 of 5 START test unique_dim_customers_customer_key ............................ [RUN]
[0m13:20:00  3 of 5 PASS not_null_dim_customers_customer_unique_id .......................... [[32mPASS[0m in 1.58s]
[0m13:20:01  4 of 5 FAIL 98976 unique_dim_customers_customer_id ............................. [[31mFAIL 98976[0m in 2.35s]
[0m13:20:02  5 of 5 FAIL 98976 unique_dim_customers_customer_key ............................ [[31mFAIL 98976[0m in 1.90s]
[0m13:20:02  
[0m13:20:02  Finished running 5 data tests in 0 hours 0 minutes and 3.29 seconds (3.29s).
[0m13:20:02  
[0m13:20:02  [31mCompleted with 2 errors, 0 partial successes, and 0 warnings:[0m
[0m13:20:02  
[0m13:20:02  [31mFailure in test unique_dim_customers_customer_id (dbt/models/marts/schema.yml)[0m
[0m13:20:02    Got 98976 results, configured to fail if != 0
[0m13:20:02  
[0m13:20:02    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/unique_dim_customers_customer_id.sql
[0m13:20:02  
[0m13:20:02  [31mFailure in test unique_dim_customers_customer_key (dbt/models/marts/schema.yml)[0m
[0m13:20:02    Got 98976 results, configured to fail if != 0
[0m13:20:02  
[0m13:20:02    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/unique_dim_customers_customer_key.sql
[0m13:20:02  
[0m13:20:02  Done. PASS=3 WARN=0 ERROR=2 SKIP=0 NO-OP=0 TOTAL=5
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_custoemrs
[?2004l[0m13:20:42  Running with dbt=1.11.2
[0m13:20:42  Registered adapter: postgres=1.10.0
[0m13:20:42  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:20:42  The selection criterion 'dim_custoemrs' does not match any enabled nodes
[0m13:20:42  Nothing to do. Try checking your model configs and model specification args
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbrt [K[K[Kt z[Krun --select dim_cuso[K[Kt[Kstomers
[?2004l[0m13:21:04  Running with dbt=1.11.2
[0m13:21:04  Registered adapter: postgres=1.10.0
[0m13:21:05  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:21:05  
[0m13:21:05  Concurrency: 4 threads (target='dev')
[0m13:21:05  
[0m13:21:05  1 of 1 START sql table model analytics_marts.dim_customers ..................... [RUN]
[0m13:21:05  1 of 1 ERROR creating sql table model analytics_marts.dim_customers ............ [[31mERROR[0m in 0.09s]
[0m13:21:05  
[0m13:21:05  Finished running 1 table model in 0 hours 0 minutes and 0.29 seconds (0.29s).
[0m13:21:05  
[0m13:21:05  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m13:21:05  
[0m13:21:05  [31mFailure in model dim_customers (dbt/models/marts/dim_customers.sql)[0m
[0m13:21:05    Database Error in model dim_customers (dbt/models/marts/dim_customers.sql)
  syntax error at or near "FROM"
  LINE 31:     FROM "olist_dw"."analytics_staging"."stg_geolocation"
               ^
  compiled code at target/run/brazilian_ecommerce/dbt/models/marts/dim_customers.sql
[0m13:21:05  
[0m13:21:05    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/dim_customers.sql
[0m13:21:05  
[0m13:21:05  Done. PASS=0 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=1
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt test --seel[K[Klect [K[K[K[K[K[K[K[K[K[K[K[K[K[Krun --select dim_customers
[?2004l[0m13:22:08  Running with dbt=1.11.2
[0m13:22:09  Registered adapter: postgres=1.10.0
[0m13:22:10  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:22:10  
[0m13:22:10  Concurrency: 4 threads (target='dev')
[0m13:22:10  
[0m13:22:10  1 of 1 START sql table model analytics_marts.dim_customers ..................... [RUN]
[0m13:22:11  1 of 1 OK created sql table model analytics_marts.dim_customers ................ [[32mSELECT 99441[0m in 1.38s]
[0m13:22:11  
[0m13:22:11  Finished running 1 table model in 0 hours 0 minutes and 1.59 seconds (1.59s).
[0m13:22:11  
[0m13:22:11  [32mCompleted successfully[0m
[0m13:22:11  
[0m13:22:11  Done. PASS=1 WARN=0 ERROR=0 SKIP=0 NO-OP=0 TOTAL=1
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt test --select dim_custoemr[K[K[Kmers
[?2004l[0m13:22:26  Running with dbt=1.11.2
[0m13:22:26  Registered adapter: postgres=1.10.0
[0m13:22:27  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:22:27  
[0m13:22:27  Concurrency: 4 threads (target='dev')
[0m13:22:27  
[0m13:22:27  1 of 5 START test not_null_dim_customers_customer_id ........................... [RUN]
[0m13:22:27  2 of 5 START test not_null_dim_customers_customer_key .......................... [RUN]
[0m13:22:27  3 of 5 START test not_null_dim_customers_customer_unique_id .................... [RUN]
[0m13:22:27  4 of 5 START test unique_dim_customers_customer_id ............................. [RUN]
[0m13:22:27  1 of 5 PASS not_null_dim_customers_customer_id ................................. [[32mPASS[0m in 0.15s]
[0m13:22:27  3 of 5 PASS not_null_dim_customers_customer_unique_id .......................... [[32mPASS[0m in 0.15s]
[0m13:22:27  2 of 5 PASS not_null_dim_customers_customer_key ................................ [[32mPASS[0m in 0.15s]
[0m13:22:27  5 of 5 START test unique_dim_customers_customer_key ............................ [RUN]
[0m13:22:27  4 of 5 PASS unique_dim_customers_customer_id ................................... [[32mPASS[0m in 0.22s]
[0m13:22:27  5 of 5 PASS unique_dim_customers_customer_key .................................. [[32mPASS[0m in 0.12s]
[0m13:22:27  
[0m13:22:27  Finished running 5 data tests in 0 hours 0 minutes and 0.44 seconds (0.44s).
[0m13:22:27  
[0m13:22:27  [32mCompleted successfully[0m
[0m13:22:27  
[0m13:22:27  Done. PASS=5 WARN=0 ERROR=0 SKIP=0 NO-OP=0 TOTAL=5
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run dim[K[K[K--select dim_orders
[?2004l[0m13:53:09  Running with dbt=1.11.2
[0m13:53:09  Registered adapter: postgres=1.10.0
[0m13:53:10  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:53:10  
[0m13:53:10  Concurrency: 4 threads (target='dev')
[0m13:53:10  
[0m13:53:10  1 of 1 START sql table model analytics_marts.dim_orders ........................ [RUN]
[0m13:53:10  1 of 1 ERROR creating sql table model analytics_marts.dim_orders ............... [[31mERROR[0m in 0.08s]
[0m13:53:10  
[0m13:53:10  Finished running 1 table model in 0 hours 0 minutes and 0.35 seconds (0.35s).
[0m13:53:11  
[0m13:53:11  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m13:53:11  
[0m13:53:11  [31mFailure in model dim_orders (dbt/models/marts/dim_orders.sql)[0m
[0m13:53:11    Database Error in model dim_orders (dbt/models/marts/dim_orders.sql)
  syntax error at or near "DATE_PART"
  LINE 56:     DATE_PART(
               ^
  compiled code at target/run/brazilian_ecommerce/dbt/models/marts/dim_orders.sql
[0m13:53:11  
[0m13:53:11    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/dim_orders.sql
[0m13:53:11  
[0m13:53:11  Done. PASS=0 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=1
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_orders
[?2004l[0m13:53:32  Running with dbt=1.11.2
[0m13:53:33  Registered adapter: postgres=1.10.0
[0m13:53:33  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:53:33  
[0m13:53:33  Concurrency: 4 threads (target='dev')
[0m13:53:33  
[0m13:53:34  1 of 1 START sql table model analytics_marts.dim_orders ........................ [RUN]
[0m13:53:34  1 of 1 ERROR creating sql table model analytics_marts.dim_orders ............... [[31mERROR[0m in 0.09s]
[0m13:53:34  
[0m13:53:34  Finished running 1 table model in 0 hours 0 minutes and 0.36 seconds (0.36s).
[0m13:53:34  
[0m13:53:34  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m13:53:34  
[0m13:53:34  [31mFailure in model dim_orders (dbt/models/marts/dim_orders.sql)[0m
[0m13:53:34    Database Error in model dim_orders (dbt/models/marts/dim_orders.sql)
  column o.order_delivered_ts does not exist
  LINE 58:         o.order_delivered_ts - o.order_purchase_ts
                   ^
  compiled code at target/run/brazilian_ecommerce/dbt/models/marts/dim_orders.sql
[0m13:53:34  
[0m13:53:34    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/dim_orders.sql
[0m13:53:34  
[0m13:53:34  Done. PASS=0 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=1
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt run --select dim_orders
[?2004l[0m13:54:21  Running with dbt=1.11.2
[0m13:54:22  Registered adapter: postgres=1.10.0
[0m13:54:22  Found 6 models, 10 data tests, 9 sources, 579 macros
[0m13:54:22  
[0m13:54:22  Concurrency: 4 threads (target='dev')
[0m13:54:22  
[0m13:54:23  1 of 1 START sql table model analytics_marts.dim_orders ........................ [RUN]
[0m13:54:25  1 of 1 OK created sql table model analytics_marts.dim_orders ................... [[32mSELECT 99441[0m in 2.28s]
[0m13:54:25  
[0m13:54:25  Finished running 1 table model in 0 hours 0 minutes and 2.55 seconds (2.55s).
[0m13:54:25  
[0m13:54:25  [32mCompleted successfully[0m
[0m13:54:25  
[0m13:54:25  Done. PASS=1 WARN=0 ERROR=0 SKIP=0 NO-OP=0 TOTAL=1
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt tests --slec[K[K[Kelc[Kect o[Kdim_orders
[?2004lUsage: dbt [OPTIONS] COMMAND [ARGS]...
Try 'dbt -h' for help.

Error: No such command 'tests'.
[?2004h(.venv) ]0;ben@Ben: ~/brazilian_e-commerce/dbt[01;32mben@Ben[00m:[01;34m~/brazilian_e-commerce/dbt[00m$ dbt test --select dom,[K[K[Kim_orders
[?2004l[0m14:23:45  Running with dbt=1.11.2
[0m14:23:45  Registered adapter: postgres=1.10.0
[0m14:23:46  [[33mWARNING[0m][MissingArgumentsPropertyInGenericTestDeprecation]: Deprecated
functionality
Found top-level arguments to test `relationships` defined on 'dim_orders' in
package 'brazilian_ecommerce' (dbt/models/marts/schema.yml). Arguments to
generic tests should be nested under the `arguments` property.
[0m14:23:46  Found 6 models, 18 data tests, 9 sources, 579 macros
[0m14:23:46  
[0m14:23:46  Concurrency: 4 threads (target='dev')
[0m14:23:46  
[0m14:23:46  1 of 8 START test not_null_dim_orders_customer_key ............................. [RUN]
[0m14:23:46  2 of 8 START test not_null_dim_orders_delivery_duration_days ................... [RUN]
[0m14:23:46  3 of 8 START test not_null_dim_orders_order_id ................................. [RUN]
[0m14:23:46  4 of 8 START test not_null_dim_orders_order_key ................................ [RUN]
[0m14:23:46  1 of 8 PASS not_null_dim_orders_customer_key ................................... [[32mPASS[0m in 0.11s]
[0m14:23:46  4 of 8 PASS not_null_dim_orders_order_key ...................................... [[32mPASS[0m in 0.11s]
[0m14:23:46  3 of 8 PASS not_null_dim_orders_order_id ....................................... [[32mPASS[0m in 0.12s]
[0m14:23:46  2 of 8 FAIL 2965 not_null_dim_orders_delivery_duration_days .................... [[31mFAIL 2965[0m in 0.12s]
[0m14:23:46  5 of 8 START test relationships_dim_orders_customer_key__customer_key__ref_dim_customers_  [RUN]
[0m14:23:46  6 of 8 START test relationships_dim_orders_order_purchase_date_key__date_key__ref_dim_date_  [RUN]
[0m14:23:46  7 of 8 START test unique_dim_orders_order_id ................................... [RUN]
[0m14:23:46  8 of 8 START test unique_dim_orders_order_key .................................. [RUN]
[0m14:23:46  6 of 8 PASS relationships_dim_orders_order_purchase_date_key__date_key__ref_dim_date_  [[32mPASS[0m in 0.09s]
[0m14:23:46  5 of 8 PASS relationships_dim_orders_customer_key__customer_key__ref_dim_customers_  [[32mPASS[0m in 0.13s]
[0m14:23:46  8 of 8 PASS unique_dim_orders_order_key ........................................ [[32mPASS[0m in 0.16s]
[0m14:23:46  7 of 8 PASS unique_dim_orders_order_id ......................................... [[32mPASS[0m in 0.16s]
[0m14:23:46  
[0m14:23:46  Finished running 8 data tests in 0 hours 0 minutes and 0.48 seconds (0.48s).
[0m14:23:46  
[0m14:23:46  [31mCompleted with 1 error, 0 partial successes, and 0 warnings:[0m
[0m14:23:46  
[0m14:23:46  [31mFailure in test not_null_dim_orders_delivery_duration_days (dbt/models/marts/schema.yml)[0m
[0m14:23:46    Got 2965 results, configured to fail if != 0
[0m14:23:46  
[0m14:23:46    compiled code at target/compiled/brazilian_ecommerce/dbt/models/marts/schema.yml/not_null_dim_orders_delivery_duration_days.sql
[0m14:23:46  
[0m14:23:46  Done. PASS=7 WARN=0 ERROR=1 SKIP=0 NO-OP=0 TOTAL=8
[0m14:23:46  [[33mWARNING[0m][DeprecationsSummary]: Deprecated functionality
Summary of encountered deprecations:
- MissingArgumentsPropertyInGenericTestDeprecation: 2 occurrences
To see all deprecation instances instead of just the first occurrence of each,
run command again with the 