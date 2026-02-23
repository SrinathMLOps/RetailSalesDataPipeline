# Contributing Guide

## How to Extend This Project

### Adding New Data Sources

1. Create new ingestion script in `src/ingest/`
2. Add new task to Airflow DAG
3. Update data lake paths
4. Add quality checks

Example:
```python
# src/ingest/ingest_customers.py
def ingest_customer_data():
    # Your ingestion logic
    pass
```

### Adding New Transformations

1. Create new dbt model in `dbt/models/marts/`
2. Add tests in `schema.yml`
3. Run `dbt run` to test

Example:
```sql
-- dbt/models/marts/customer_lifetime_value.sql
SELECT
    customer_id,
    SUM(total_amount) as lifetime_value
FROM {{ ref('fact_sales') }}
GROUP BY customer_id
```

### Adding Data Quality Checks

1. Add validation function in `src/quality/validate_sales.py`
2. Call from main validation function

Example:
```python
def validate_revenue_range(df):
    if df['total_amount'].max() > 100000:
        raise ValueError("Suspicious high revenue detected")
```

### Adding Incremental Loads

1. Modify load script to check for existing data
2. Use `ON CONFLICT` in Postgres
3. Update dbt models to use incremental materialization

### Connecting to APIs

Replace CSV ingestion with API calls:

```python
import requests

def ingest_from_api():
    response = requests.get('https://api.example.com/orders')
    data = response.json()
    # Process and upload to MinIO
```

## Code Style

- Follow PEP 8 for Python
- Use type hints where possible
- Add docstrings to functions
- Keep functions small and focused

## Testing

Before committing:

1. Test DAG syntax:
```bash
docker exec -it <scheduler> airflow dags test sales_pipeline
```

2. Test dbt models:
```bash
docker exec -it <scheduler> bash
cd /opt/airflow/dbt
dbt test --profiles-dir .
```

## Pull Request Process

1. Create feature branch
2. Make changes
3. Test locally
4. Update documentation
5. Submit PR with description
