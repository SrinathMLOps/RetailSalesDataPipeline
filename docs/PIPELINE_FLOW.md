# Pipeline Flow Visualization

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         DATA SOURCES                             │
│                    ┌──────────────────┐                          │
│                    │   orders.csv     │                          │
│                    └────────┬─────────┘                          │
└─────────────────────────────┼──────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    ORCHESTRATION LAYER                           │
│                    ┌──────────────────┐                          │
│                    │  Apache Airflow  │                          │
│                    │   (Scheduler)    │                          │
│                    └────────┬─────────┘                          │
└─────────────────────────────┼──────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATA LAKE LAYER                             │
│                    ┌──────────────────┐                          │
│                    │      MinIO       │                          │
│                    │  (S3-Compatible) │                          │
│                    └────────┬─────────┘                          │
│                             │                                    │
│    ┌────────────────────────┼────────────────────────┐          │
│    │                        │                        │          │
│    ▼                        ▼                        ▼          │
│ ┌──────┐              ┌──────────┐            ┌──────────┐     │
│ │ RAW  │──────────────│  CLEAN   │────────────│ CURATED  │     │
│ └──────┘              └──────────┘            └──────────┘     │
│  As-is              Validated/Typed         Analytics-Ready    │
└─────────────────────────────┬──────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    WAREHOUSE LAYER                               │
│                    ┌──────────────────┐                          │
│                    │   PostgreSQL     │                          │
│                    └────────┬─────────┘                          │
│                             │                                    │
│                    ┌────────┴─────────┐                          │
│                    │                  │                          │
│                    ▼                  ▼                          │
│            ┌──────────────┐   ┌──────────────┐                  │
│            │   STAGING    │   │    MARTS     │                  │
│            │              │   │              │                  │
│            │ stg_orders   │   │ fact_sales   │                  │
│            │              │   │ daily_revenue│                  │
│            │              │   │ top_products │                  │
│            └──────────────┘   └──────────────┘                  │
└─────────────────────────────┬──────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                  TRANSFORMATION LAYER                            │
│                    ┌──────────────────┐                          │
│                    │       dbt        │                          │
│                    │  (Data Build Tool)│                         │
│                    └──────────────────┘                          │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                   CONSUMPTION LAYER                              │
│         ┌──────────────┐         ┌──────────────┐               │
│         │  Dashboards  │         │   Analytics  │               │
│         │  (Metabase)  │         │     Tools    │               │
│         └──────────────┘         └──────────────┘               │
└─────────────────────────────────────────────────────────────────┘
```

## Detailed Task Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                    AIRFLOW DAG: sales_pipeline                   │
└─────────────────────────────────────────────────────────────────┘

Task 1: ingest_raw_data
├─ Input: data/orders.csv
├─ Process: Upload to MinIO
├─ Output: s3://datalake/raw/orders/YYYYMMDD/orders.csv
└─ Duration: ~5 seconds
        │
        ▼
Task 2: transform_data
├─ Input: s3://datalake/raw/orders/YYYYMMDD/orders.csv
├─ Process: 
│  ├─ Clean: Fix types, remove nulls, deduplicate
│  └─ Curate: Calculate totals, standardize values
├─ Output: 
│  ├─ s3://datalake/clean/orders/YYYYMMDD/orders.csv
│  └─ s3://datalake/curated/orders/YYYYMMDD/orders.csv
└─ Duration: ~10 seconds
        │
        ▼
Task 3: validate_data_quality
├─ Input: s3://datalake/curated/orders/YYYYMMDD/orders.csv
├─ Process: Run quality checks
│  ├─ Check: No nulls in order_id
│  ├─ Check: price > 0
│  ├─ Check: quantity >= 1
│  ├─ Check: Valid dates
│  └─ Check: No duplicates
├─ Output: Pass/Fail status
└─ Duration: ~5 seconds
        │
        ▼
Task 4: load_to_warehouse
├─ Input: s3://datalake/curated/orders/YYYYMMDD/orders.csv
├─ Process: Load to Postgres
│  ├─ Truncate staging.stg_orders
│  └─ Insert curated data
├─ Output: staging.stg_orders (populated)
└─ Duration: ~5 seconds
        │
        ▼
Task 5: dbt_run_models
├─ Input: staging.stg_orders
├─ Process: Run dbt transformations
│  ├─ Build: marts.fact_sales
│  ├─ Build: marts.daily_revenue
│  ├─ Build: marts.top_products
│  └─ Build: marts.revenue_by_country
├─ Output: All marts tables populated
└─ Duration: ~10 seconds
        │
        ▼
Task 6: dbt_test_models
├─ Input: All marts tables
├─ Process: Run dbt tests
│  ├─ Test: unique, not_null
│  ├─ Test: positive values
│  └─ Test: referential integrity
├─ Output: Test results (pass/fail)
└─ Duration: ~5 seconds

Total Pipeline Duration: ~40 seconds
```

## Data Transformation Flow

```
RAW Layer (orders.csv)
┌─────────────────────────────────────────────────────────┐
│ order_id | customer_id | product | price | quantity ... │
│ "1001"   | "C001"      | Laptop  | 899.99| 1        ... │
│ "1002"   | "C002"      | Mouse   | 25.50 | 2        ... │
└─────────────────────────────────────────────────────────┘
                        │
                        │ CLEAN: Fix types, handle nulls
                        ▼
CLEAN Layer
┌─────────────────────────────────────────────────────────┐
│ order_id | customer_id | product | price  | quantity    │
│ 1001     | C001        | Laptop  | 899.99 | 1           │
│ 1002     | C002        | Mouse   | 25.50  | 2           │
└─────────────────────────────────────────────────────────┘
                        │
                        │ CURATE: Add derived fields
                        ▼
CURATED Layer
┌──────────────────────────────────────────────────────────────┐
│ order_id | customer_id | product | price | qty | total_amount│
│ 1001     | C001        | Laptop  | 899.99| 1   | 899.99      │
│ 1002     | C002        | Mouse   | 25.50 | 2   | 51.00       │
└──────────────────────────────────────────────────────────────┘
                        │
                        │ LOAD: Insert to warehouse
                        ▼
STAGING (staging.stg_orders)
┌──────────────────────────────────────────────────────────────┐
│ order_id | customer_id | product | price | qty | total_amount│
│ 1001     | C001        | Laptop  | 899.99| 1   | 899.99      │
│ 1002     | C002        | Mouse   | 25.50 | 2   | 51.00       │
└──────────────────────────────────────────────────────────────┘
                        │
                        │ DBT: Transform & aggregate
                        ▼
MARTS (fact_sales, daily_revenue, top_products)
┌─────────────────────────────────────────────────────────────┐
│ fact_sales: Enriched with date parts                        │
│ daily_revenue: Aggregated by date                           │
│ top_products: Aggregated by product                         │
│ revenue_by_country: Aggregated by country                   │
└─────────────────────────────────────────────────────────────┘
```

## Error Handling Flow

```
┌──────────────┐
│  Task Start  │
└──────┬───────┘
       │
       ▼
┌──────────────┐      Success      ┌──────────────┐
│  Execute     │─────────────────→ │  Next Task   │
│  Task Logic  │                    └──────────────┘
└──────┬───────┘
       │
       │ Failure
       ▼
┌──────────────┐
│  Log Error   │
└──────┬───────┘
       │
       ▼
┌──────────────┐      Retry < Max   ┌──────────────┐
│  Check       │─────────────────→ │  Retry Task  │
│  Retry Count │                    └──────┬───────┘
└──────┬───────┘                           │
       │                                   │
       │ Retry >= Max                      │
       ▼                                   │
┌──────────────┐                           │
│  Mark Failed │←──────────────────────────┘
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  Stop        │
│  Pipeline    │
└──────────────┘
```

## Data Quality Check Flow

```
┌─────────────────────┐
│  Curated Data       │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Check: No Nulls    │──→ FAIL ──→ Stop Pipeline
└──────────┬──────────┘
           │ PASS
           ▼
┌─────────────────────┐
│  Check: Positive    │──→ FAIL ──→ Stop Pipeline
│  Values             │
└──────────┬──────────┘
           │ PASS
           ▼
┌─────────────────────┐
│  Check: Valid Dates │──→ FAIL ──→ Stop Pipeline
└──────────┬──────────┘
           │ PASS
           ▼
┌─────────────────────┐
│  Check: No Dupes    │──→ FAIL ──→ Stop Pipeline
└──────────┬──────────┘
           │ PASS
           ▼
┌─────────────────────┐
│  All Checks Passed  │
│  Continue Pipeline  │
└─────────────────────┘
```

## dbt Model Lineage

```
┌─────────────────────────────────────────────────────────┐
│                    SOURCE                                │
│              staging.stg_orders                          │
│         (Postgres staging table)                         │
└────────────────────┬────────────────────────────────────┘
                     │
                     │ ref('stg_orders')
                     │
        ┌────────────┴────────────┐
        │                         │
        ▼                         ▼
┌──────────────┐          ┌──────────────┐
│   STAGING    │          │   STAGING    │
│              │          │              │
│ stg_orders   │          │ stg_orders   │
│   (view)     │          │   (view)     │
└──────┬───────┘          └──────┬───────┘
       │                         │
       │ ref('stg_orders')       │ ref('stg_orders')
       │                         │
       ▼                         ▼
┌──────────────┐          ┌──────────────────────┐
│    MARTS     │          │       MARTS          │
│              │          │                      │
│ fact_sales   │          │  daily_revenue       │
│  (table)     │          │  top_products        │
│              │          │  revenue_by_country  │
└──────────────┘          └──────────────────────┘
```

## Monitoring Points

```
Pipeline Execution
├─ Start Time
├─ Task 1: ingest_raw_data
│  ├─ Start: timestamp
│  ├─ Duration: X seconds
│  ├─ Rows: N
│  └─ Status: Success/Fail
├─ Task 2: transform_data
│  ├─ Input Rows: N
│  ├─ Output Rows (clean): M
│  ├─ Output Rows (curated): K
│  └─ Status: Success/Fail
├─ Task 3: validate_data_quality
│  ├─ Checks Run: 8
│  ├─ Checks Passed: 8
│  └─ Status: Success/Fail
├─ Task 4: load_to_warehouse
│  ├─ Rows Loaded: K
│  └─ Status: Success/Fail
├─ Task 5: dbt_run_models
│  ├─ Models Built: 4
│  └─ Status: Success/Fail
├─ Task 6: dbt_test_models
│  ├─ Tests Run: 12
│  ├─ Tests Passed: 12
│  └─ Status: Success/Fail
└─ Total Duration: Y seconds
```
