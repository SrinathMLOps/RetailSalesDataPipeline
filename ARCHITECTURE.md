# Architecture Overview

## System Architecture

```
┌─────────────┐
│  CSV Data   │
│  Source     │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────────────────────────┐
│                    Apache Airflow                        │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐        │
│  │  Ingest    │→ │ Transform  │→ │  Validate  │        │
│  │   Task     │  │    Task    │  │    Task    │        │
│  └────────────┘  └────────────┘  └────────────┘        │
└───────┬──────────────────┬──────────────┬───────────────┘
        │                  │              │
        ▼                  ▼              ▼
┌──────────────────────────────────────────────┐
│           MinIO (Data Lake)                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  │
│  │   RAW    │→ │  CLEAN   │→ │ CURATED  │  │
│  │  Layer   │  │  Layer   │  │  Layer   │  │
│  └──────────┘  └──────────┘  └──────────┘  │
└──────────────────┬───────────────────────────┘
                   │
                   ▼
┌──────────────────────────────────────────────┐
│         PostgreSQL Warehouse                 │
│  ┌──────────────────────────────────────┐   │
│  │  staging.stg_orders                  │   │
│  └──────────────┬───────────────────────┘   │
│                 │                            │
│                 ▼                            │
│  ┌──────────────────────────────────────┐   │
│  │         dbt Transformations          │   │
│  │  ┌────────────┐  ┌────────────┐     │   │
│  │  │fact_sales  │  │daily_revenue│    │   │
│  │  └────────────┘  └────────────┘     │   │
│  │  ┌────────────┐  ┌────────────┐     │   │
│  │  │top_products│  │revenue_by  │     │   │
│  │  │            │  │country     │     │   │
│  │  └────────────┘  └────────────┘     │   │
│  └──────────────────────────────────────┘   │
└──────────────────────────────────────────────┘
```

## Data Flow

### 1. Ingestion Layer
- **Source**: CSV files (orders.csv)
- **Destination**: MinIO RAW layer
- **Process**: Direct copy, no transformations
- **Storage**: `s3://datalake/raw/orders/YYYYMMDD/orders.csv`

### 2. Transformation Layer

#### RAW → CLEAN
- Convert data types (dates, numbers)
- Handle missing values
- Remove duplicates
- Fix invalid data (negative prices, zero quantities)
- **Storage**: `s3://datalake/clean/orders/YYYYMMDD/orders.csv`

#### CLEAN → CURATED
- Calculate derived fields (total_amount)
- Standardize values (country names)
- Select final columns
- Analytics-ready format
- **Storage**: `s3://datalake/curated/orders/YYYYMMDD/orders.csv`

### 3. Quality Layer
Data validation checks before warehouse load:
- No nulls in critical fields
- Positive values for price/quantity
- Valid date formats
- No duplicate primary keys
- **Action**: Pipeline fails if checks don't pass

### 4. Warehouse Layer
- **Staging**: `staging.stg_orders` (raw load from curated)
- **Marts**: Transformed tables via dbt
  - `marts.fact_sales` - Core fact table
  - `marts.daily_revenue` - Daily aggregations
  - `marts.top_products` - Product metrics
  - `marts.revenue_by_country` - Geographic breakdown

### 5. Orchestration
- **Tool**: Apache Airflow
- **Schedule**: Daily (@daily)
- **Tasks**: 6 sequential tasks
- **Monitoring**: Airflow UI, logs, alerts

## Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| Orchestration | Apache Airflow | Workflow scheduling & monitoring |
| Data Lake | MinIO | S3-compatible object storage |
| Warehouse | PostgreSQL | Relational data warehouse |
| Transformation | dbt | SQL-based transformations & tests |
| Containerization | Docker | Service isolation & deployment |
| Language | Python 3.10 | ETL scripts |

## Data Lake Layers

### RAW Layer
- **Purpose**: Immutable source of truth
- **Format**: Exact copy of source
- **Retention**: Indefinite
- **Schema**: None (schema-on-read)

### CLEAN Layer
- **Purpose**: Cleaned, validated data
- **Format**: Standardized CSV
- **Retention**: 90 days
- **Schema**: Enforced data types

### CURATED Layer
- **Purpose**: Analytics-ready datasets
- **Format**: Enriched, aggregated
- **Retention**: 30 days
- **Schema**: Business-defined

## Scalability Considerations

### Current (Beginner)
- Single CSV file
- Daily batch processing
- Full refresh loads
- Local Docker deployment

### Future Enhancements
- Multiple data sources (APIs, databases)
- Incremental loads (CDC)
- Partitioned data lake
- Distributed processing (Spark)
- Cloud deployment (AWS/GCP/Azure)
- Real-time streaming (Kafka)
- Data catalog (DataHub)
- Monitoring (Prometheus/Grafana)

## Security

- Environment variables for credentials
- No hardcoded passwords
- Network isolation via Docker
- Role-based access (future)

## Monitoring & Observability

- Airflow task logs
- Row count tracking
- Data quality metrics
- Pipeline execution time
- Failure alerts (configurable)
