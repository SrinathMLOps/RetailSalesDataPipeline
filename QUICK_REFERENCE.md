# Quick Reference Guide

## 🚀 Quick Start

```bash
# Windows
start.bat

# Mac/Linux
chmod +x start.sh
./start.sh
```

## 🔗 Service URLs

| Service | URL | Credentials |
|---------|-----|-------------|
| Airflow | http://localhost:8080 | airflow / airflow |
| MinIO | http://localhost:9001 | minioadmin / minioadmin |
| Postgres | localhost:5432 | airflow / airflow / warehouse |

## 📋 Common Commands

### Docker Management
```bash
# Start all services
docker-compose up -d

# Stop all services
docker-compose down

# View logs
docker-compose logs -f [service-name]

# Restart service
docker-compose restart [service-name]

# Check status
docker-compose ps

# Remove everything (including data)
docker-compose down -v
```

### Airflow Commands
```bash
# Access Airflow CLI
docker exec -it <scheduler-container> bash

# List DAGs
airflow dags list

# Test DAG
airflow dags test sales_pipeline

# Trigger DAG
airflow dags trigger sales_pipeline

# View task logs
airflow tasks logs sales_pipeline ingest_raw_data <execution-date>
```

### Postgres Commands
```bash
# Connect to Postgres
docker exec -it <postgres-container> psql -U airflow -d warehouse

# List schemas
\dn

# List tables
\dt staging.*
\dt marts.*

# Describe table
\d staging.stg_orders

# Query data
SELECT * FROM marts.fact_sales LIMIT 10;

# Exit
\q
```

### dbt Commands
```bash
# Access container
docker exec -it <scheduler-container> bash
cd /opt/airflow/dbt

# Install packages
dbt deps --profiles-dir .

# Run all models
dbt run --profiles-dir .

# Run specific model
dbt run --models fact_sales --profiles-dir .

# Test models
dbt test --profiles-dir .

# Generate docs
dbt docs generate --profiles-dir .
```

### MinIO Commands
```bash
# Via MinIO Console (UI)
http://localhost:9001

# List buckets
# Browse to datalake bucket
# Navigate folders: raw/, clean/, curated/
```

## 📊 Pipeline Flow

```
1. ingest_raw_data       → Upload CSV to MinIO (raw/)
2. transform_data        → Clean & curate data (clean/, curated/)
3. validate_data_quality → Run quality checks
4. load_to_warehouse     → Load to Postgres staging
5. dbt_run_models        → Create fact/dimension tables
6. dbt_test_models       → Validate transformations
```

## 🗂️ Data Lake Structure

```
datalake/
├── raw/
│   └── orders/
│       └── YYYYMMDD/
│           └── orders.csv
├── clean/
│   └── orders/
│       └── YYYYMMDD/
│           └── orders.csv
└── curated/
    └── orders/
        └── YYYYMMDD/
            └── orders.csv
```

## 🗄️ Warehouse Schema

```
warehouse (database)
├── staging (schema)
│   └── stg_orders
└── marts (schema)
    ├── fact_sales
    ├── daily_revenue
    ├── top_products
    └── revenue_by_country
```

## 🔍 Troubleshooting

### DAG not appearing
```bash
# Wait 30 seconds, then check logs
docker-compose logs airflow-scheduler
```

### Task fails
```bash
# View task logs in Airflow UI
# Or via CLI:
docker-compose logs airflow-scheduler | grep ERROR
```

### Connection errors
```bash
# Verify all containers running
docker-compose ps

# Restart services
docker-compose restart
```

### Reset everything
```bash
docker-compose down -v
docker-compose up -d
```

## 📝 File Locations

| Component | Location |
|-----------|----------|
| DAGs | `dags/` |
| Python code | `src/` |
| dbt models | `dbt/models/` |
| Sample data | `data/orders.csv` |
| Logs | `logs/` |
| Config | `.env` |

## 🎯 Key Metrics to Monitor

```sql
-- Row counts
SELECT 'staging' as layer, COUNT(*) FROM staging.stg_orders
UNION ALL
SELECT 'marts', COUNT(*) FROM marts.fact_sales;

-- Revenue metrics
SELECT 
    SUM(total_amount) as total_revenue,
    AVG(total_amount) as avg_order_value,
    COUNT(DISTINCT customer_id) as unique_customers
FROM marts.fact_sales;

-- Daily trends
SELECT * FROM marts.daily_revenue ORDER BY order_date DESC LIMIT 7;

-- Top products
SELECT * FROM marts.top_products ORDER BY total_revenue DESC LIMIT 5;
```

## 🔧 Configuration Files

| File | Purpose |
|------|---------|
| `.env` | Environment variables |
| `docker-compose.yml` | Service definitions |
| `dbt/profiles.yml` | dbt connection config |
| `dbt/dbt_project.yml` | dbt project config |
| `requirements.txt` | Python dependencies |

## 📚 Documentation

- **README.md** - Project overview
- **SETUP_GUIDE.md** - Detailed setup instructions
- **ARCHITECTURE.md** - System architecture
- **TESTING_GUIDE.md** - How to test
- **CONTRIBUTING.md** - How to extend
- **PROJECT_SHOWCASE.md** - Portfolio showcase

## 🆘 Getting Help

1. Check logs: `docker-compose logs [service]`
2. Review documentation in this repo
3. Check official docs:
   - [Airflow](https://airflow.apache.org/docs/)
   - [dbt](https://docs.getdbt.com/)
   - [MinIO](https://min.io/docs/)
   - [PostgreSQL](https://www.postgresql.org/docs/)

## 🎓 Learning Resources

- **Airflow**: https://airflow.apache.org/docs/apache-airflow/stable/tutorial.html
- **dbt**: https://docs.getdbt.com/docs/introduction
- **Data Engineering**: https://github.com/DataTalksClub/data-engineering-zoomcamp
- **SQL**: https://mode.com/sql-tutorial/

## ⚡ Pro Tips

1. Always check Airflow UI for task status
2. Use `docker-compose logs -f` to watch logs in real-time
3. Test individual components before running full pipeline
4. Keep sample data small for faster testing
5. Use dbt docs for understanding model lineage
6. Monitor Docker resource usage with `docker stats`
7. Commit `.env.example`, not `.env`
8. Use version control for all code changes

## 🚦 Status Indicators

### Airflow Task Colors
- 🟢 Green = Success
- 🔴 Red = Failed
- 🟡 Yellow = Running
- ⚪ White = Queued
- 🔵 Blue = Skipped

### Docker Container Status
- `Up` = Running
- `Exited` = Stopped
- `Restarting` = Unhealthy

## 📞 Support

For issues or questions:
1. Check TROUBLESHOOTING section in SETUP_GUIDE.md
2. Review logs for error messages
3. Search GitHub issues
4. Create new issue with logs and error details
