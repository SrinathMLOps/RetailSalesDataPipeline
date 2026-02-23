# Testing Guide

## How to Test Your Pipeline

### 1. Test Individual Components

#### Test Ingestion
```bash
# Access Airflow scheduler container
docker exec -it <scheduler-container-id> bash

# Run ingestion script
cd /opt/airflow
python -m src.ingest.ingest_sales

# Verify in MinIO
# Go to http://localhost:9001
# Check datalake bucket → raw/orders/
```

#### Test Transformation
```bash
# Run transformation script
python -m src.transform.clean_sales

# Verify in MinIO
# Check datalake bucket → clean/ and curated/
```

#### Test Data Quality
```bash
# Run validation script
python -m src.quality.validate_sales

# Should see: "✓ All data quality checks passed!"
```

#### Test Load to Postgres
```bash
# Run load script
python -m src.load.load_to_postgres

# Verify in Postgres
docker exec -it <postgres-container-id> psql -U airflow -d warehouse
SELECT COUNT(*) FROM staging.stg_orders;
```

#### Test dbt Models
```bash
# Access scheduler container
docker exec -it <scheduler-container-id> bash

# Navigate to dbt project
cd /opt/airflow/dbt

# Install dbt packages
dbt deps --profiles-dir .

# Run models
dbt run --profiles-dir .

# Run tests
dbt test --profiles-dir .

# View documentation
dbt docs generate --profiles-dir .
```

### 2. Test Full Pipeline

#### Via Airflow UI
1. Go to http://localhost:8080
2. Login (airflow/airflow)
3. Find `sales_pipeline` DAG
4. Click "Trigger DAG"
5. Watch tasks turn green
6. Click on tasks to view logs

#### Via Airflow CLI
```bash
# Test DAG syntax
docker exec -it <scheduler-container-id> airflow dags test sales_pipeline

# Run specific task
docker exec -it <scheduler-container-id> airflow tasks test sales_pipeline ingest_raw_data 2024-01-01
```

### 3. Verify Results

#### Check MinIO (Data Lake)
```bash
# List all objects in bucket
docker exec -it <minio-container-id> mc ls local/datalake --recursive

# Or use MinIO Console UI
# http://localhost:9001
```

#### Check Postgres (Warehouse)
```bash
# Connect to Postgres
docker exec -it <postgres-container-id> psql -U airflow -d warehouse

# List all tables
\dt staging.*
\dt marts.*

# Check row counts
SELECT 'staging.stg_orders' as table_name, COUNT(*) as row_count FROM staging.stg_orders
UNION ALL
SELECT 'marts.fact_sales', COUNT(*) FROM marts.fact_sales
UNION ALL
SELECT 'marts.daily_revenue', COUNT(*) FROM marts.daily_revenue
UNION ALL
SELECT 'marts.top_products', COUNT(*) FROM marts.top_products
UNION ALL
SELECT 'marts.revenue_by_country', COUNT(*) FROM marts.revenue_by_country;

# View sample data
SELECT * FROM marts.fact_sales LIMIT 5;
SELECT * FROM marts.daily_revenue ORDER BY order_date DESC;
SELECT * FROM marts.top_products ORDER BY total_revenue DESC;
```

### 4. Test Data Quality Failures

#### Intentionally Break Data
```bash
# Edit data/orders.csv and add invalid data:
# - Negative price
# - Null order_id
# - Duplicate order_id
# - Invalid date

# Trigger pipeline
# It should FAIL at validate_data_quality task
```

#### Expected Behavior
- Pipeline stops at validation task
- Task shows red (failed)
- Logs show which validation failed
- Data does NOT load to warehouse

### 5. Test Error Handling

#### Test MinIO Connection Failure
```bash
# Stop MinIO
docker-compose stop minio

# Trigger pipeline
# Should fail at ingest_raw_data task

# Restart MinIO
docker-compose start minio
```

#### Test Postgres Connection Failure
```bash
# Stop Postgres
docker-compose stop postgres

# Trigger pipeline
# Should fail at load_to_warehouse task

# Restart Postgres
docker-compose start postgres
```

### 6. Performance Testing

#### Measure Pipeline Runtime
```bash
# Check DAG run duration in Airflow UI
# Go to DAG → Graph → Click on DAG run
# View "Duration" metric
```

#### Check Resource Usage
```bash
# Monitor Docker resources
docker stats

# Check container logs for memory/CPU issues
docker-compose logs --tail=100
```

### 7. Integration Testing

#### End-to-End Test
```bash
# 1. Clear all data
docker exec -it <postgres-container-id> psql -U airflow -d warehouse -c "TRUNCATE staging.stg_orders CASCADE;"

# 2. Clear MinIO bucket
# Go to MinIO Console → Delete all objects in datalake bucket

# 3. Trigger pipeline
# All tasks should succeed

# 4. Verify final state
# - MinIO has raw/clean/curated files
# - Postgres has data in all tables
# - Row counts match expectations
```

### 8. Regression Testing

#### Test After Code Changes
```bash
# 1. Make changes to code
# 2. Restart Airflow scheduler
docker-compose restart airflow-scheduler

# 3. Wait 30 seconds for DAG reload
# 4. Trigger pipeline
# 5. Verify all tasks pass
# 6. Compare results with previous run
```

### 9. Test Idempotency

#### Run Pipeline Multiple Times
```bash
# Trigger pipeline 3 times in a row
# Expected: Same results each time
# No duplicate data
# No errors

# Verify in Postgres
SELECT order_id, COUNT(*) 
FROM staging.stg_orders 
GROUP BY order_id 
HAVING COUNT(*) > 1;
# Should return 0 rows
```

### 10. Automated Testing (Future)

#### Unit Tests
```python
# tests/test_transform.py
import pytest
from src.transform.clean_sales import clean_data

def test_clean_data_removes_duplicates():
    # Test implementation
    pass

def test_clean_data_handles_nulls():
    # Test implementation
    pass
```

#### Run Tests
```bash
pytest tests/
```

## Common Issues & Solutions

### Issue: DAG not appearing
**Solution**: Wait 30-60 seconds, check scheduler logs

### Issue: Task fails with "ModuleNotFoundError"
**Solution**: Restart airflow-init to reinstall dependencies

### Issue: dbt models fail
**Solution**: Check dbt logs, verify Postgres connection

### Issue: MinIO connection timeout
**Solution**: Verify MinIO container is running, check endpoint URL

### Issue: Data quality checks fail
**Solution**: Review validation logs, check source data

## Test Checklist

Before considering your pipeline production-ready:

- [ ] All tasks run successfully
- [ ] Data appears in all lake layers (raw/clean/curated)
- [ ] Warehouse tables populated correctly
- [ ] dbt models build without errors
- [ ] dbt tests pass
- [ ] Data quality checks pass
- [ ] Pipeline is idempotent (can run multiple times)
- [ ] Error handling works (fails gracefully)
- [ ] Logs are clear and helpful
- [ ] Documentation is up to date

## Next Steps

Once all tests pass:
1. Add more test cases
2. Implement CI/CD
3. Add monitoring alerts
4. Create dashboards
5. Deploy to production environment
