# Frequently Asked Questions (FAQ)

## General Questions

### What is this project?
A beginner-friendly, production-style data engineering project that demonstrates a complete ETL pipeline with data lake layers, warehouse transformations, orchestration, and data quality checks.

### Who is this for?
- Beginners learning data engineering
- Students building portfolio projects
- Developers transitioning to data engineering
- Anyone wanting hands-on experience with modern data tools

### What will I learn?
- Building ETL/ELT pipelines
- Data lake architecture (medallion pattern)
- Data warehouse modeling
- Workflow orchestration with Airflow
- SQL transformations with dbt
- Data quality validation
- Docker containerization

### How long does it take to complete?
- Initial setup: 15 minutes
- Understanding the code: 2-3 hours
- Making modifications: 1-2 days
- Building extensions: 1-2 weeks

## Setup Questions

### Do I need to install Python/Postgres/Airflow separately?
No! Everything runs in Docker containers. You only need Docker Desktop installed.

### What are the system requirements?
- 8GB RAM minimum (16GB recommended)
- 10GB free disk space
- Docker Desktop 4.0+
- Internet connection

### Can I run this on Windows/Mac/Linux?
Yes! The project works on all platforms. Use `start.bat` for Windows or `start.sh` for Mac/Linux.

### How much does it cost to run?
$0 - Everything runs locally on your machine. No cloud costs.

### Can I run this on a cloud VM?
Yes! You can deploy to AWS EC2, GCP Compute Engine, or Azure VM. Just ensure Docker is installed.

## Technical Questions

### Why MinIO instead of AWS S3?
MinIO is S3-compatible and runs locally, making it perfect for learning without cloud costs. You can easily switch to real S3 later.

### Why Postgres instead of Snowflake/BigQuery?
Postgres is free, runs locally, and teaches core SQL concepts that apply to any warehouse. The patterns work the same on cloud warehouses.

### Why Airflow instead of other orchestrators?
Airflow is industry-standard, open-source, and has a great UI. Skills transfer directly to production environments.

### What's the difference between RAW/CLEAN/CURATED?
- **RAW**: Exact copy of source data (immutable)
- **CLEAN**: Fixed data types, removed nulls/duplicates
- **CURATED**: Analytics-ready with derived fields

### Why use dbt for transformations?
dbt provides:
- Version control for SQL
- Automated testing
- Documentation generation
- Dependency management
- Best practices built-in

## Troubleshooting Questions

### Services won't start - what do I do?
```bash
# Stop everything
docker-compose down -v

# Clean up
docker system prune -a

# Start fresh
docker-compose up -d
```

### DAG not appearing in Airflow UI?
- Wait 30-60 seconds for Airflow to scan
- Refresh the page
- Check logs: `docker-compose logs airflow-scheduler`
- Verify no syntax errors in `dags/sales_pipeline.py`

### Task fails with "Connection refused"?
Services might not be fully started. Wait 2-3 minutes after `docker-compose up -d`.

### "Port already in use" error?
Another service is using the port. Either:
- Stop the other service
- Change ports in `docker-compose.yml`

### Pipeline runs but no data in warehouse?
Check each task's logs in Airflow UI. The error will show which step failed.

### dbt models fail to build?
```bash
# Access container
docker exec -it <scheduler-container> bash
cd /opt/airflow/dbt

# Check connection
dbt debug --profiles-dir .

# Run with verbose logging
dbt run --profiles-dir . --debug
```

## Usage Questions

### How do I add my own data?
1. Replace `data/orders.csv` with your CSV
2. Update column names in transformation scripts
3. Modify dbt models to match your schema
4. Trigger the pipeline

### How do I connect to an API instead of CSV?
Modify `src/ingest/ingest_sales.py`:
```python
import requests

def ingest_from_api():
    response = requests.get('https://api.example.com/data')
    data = response.json()
    # Convert to CSV and upload to MinIO
```

### How do I schedule the pipeline to run automatically?
The DAG is already scheduled daily (`@daily`). To change:
```python
# In dags/sales_pipeline.py
schedule_interval='@hourly'  # or '0 0 * * *' for cron
```

### How do I add email alerts?
Update `default_args` in `dags/sales_pipeline.py`:
```python
default_args = {
    'email': ['your-email@example.com'],
    'email_on_failure': True,
    'email_on_retry': True,
}
```

Then configure SMTP in Airflow settings.

### How do I add more transformations?
Create new dbt model in `dbt/models/marts/`:
```sql
-- customer_metrics.sql
SELECT
    customer_id,
    COUNT(*) as total_orders,
    SUM(total_amount) as lifetime_value
FROM {{ ref('fact_sales') }}
GROUP BY customer_id
```

### How do I query the data?
```bash
# Connect to Postgres
docker exec -it <postgres-container> psql -U airflow -d warehouse

# Run queries
SELECT * FROM marts.fact_sales LIMIT 10;
```

## Architecture Questions

### What's the data flow?
CSV → Airflow → MinIO (RAW→CLEAN→CURATED) → Postgres → dbt → Analytics

### Why separate staging and marts schemas?
- **Staging**: Raw data from sources (minimal transformation)
- **Marts**: Business-ready tables (heavy transformation)

This separation follows dimensional modeling best practices.

### What's the difference between ETL and ELT?
- **ETL**: Transform before loading (this project does both)
- **ELT**: Load then transform (dbt part is ELT)

Modern data warehouses prefer ELT.

### How does Airflow know when to run tasks?
Tasks have dependencies defined with `>>`:
```python
task1 >> task2 >> task3
```
Task2 only runs after task1 succeeds.

### What happens if a task fails?
- Pipeline stops at failed task
- Airflow retries (configurable)
- After max retries, marks as failed
- Downstream tasks don't run

## Extension Questions

### Can I add real-time streaming?
Yes! Add Kafka:
1. Add Kafka to `docker-compose.yml`
2. Create Kafka consumer in `src/ingest/`
3. Stream to MinIO or directly to Postgres

### Can I add a dashboard?
Yes! Options:
- **Metabase**: Add to docker-compose, connect to Postgres
- **Tableau**: Connect to Postgres on localhost:5432
- **Superset**: Add to docker-compose

### Can I deploy to production?
Yes! Steps:
1. Replace MinIO with AWS S3
2. Replace local Postgres with RDS/Redshift
3. Deploy Airflow to AWS MWAA or Kubernetes
4. Add monitoring (CloudWatch, Datadog)
5. Implement CI/CD

### Can I use this for my company?
Yes! The architecture scales. You'll need to:
- Add authentication/authorization
- Implement proper secrets management
- Add monitoring and alerting
- Scale compute resources
- Add data governance

### How do I add incremental loads?
Modify `src/load/load_to_postgres.py`:
```python
# Instead of TRUNCATE, use:
INSERT INTO staging.stg_orders
SELECT * FROM new_data
WHERE order_date > (SELECT MAX(order_date) FROM staging.stg_orders)
```

Update dbt models to use incremental materialization.

## Learning Questions

### I'm new to data engineering - where do I start?
1. Run the pipeline successfully
2. Read `GETTING_STARTED.md`
3. Understand each task in the DAG
4. Modify the sample data
5. Read `ARCHITECTURE.md`
6. Make small changes and observe results

### What should I learn next?
After mastering this project:
- Apache Spark for big data
- Kafka for streaming
- Cloud platforms (AWS/GCP/Azure)
- Data modeling (Kimball/Inmon)
- Data governance and security

### How do I showcase this in my portfolio?
1. Push to GitHub with good README
2. Add screenshots of Airflow/MinIO/queries
3. Document what you learned
4. Explain architecture decisions
5. Show any extensions you built

See `PROJECT_SHOWCASE.md` for details.

### What jobs can I apply for with this project?
- Junior Data Engineer
- ETL Developer
- Data Pipeline Engineer
- Analytics Engineer
- BI Developer

## Performance Questions

### How do I make the pipeline faster?
- Use parallel tasks in Airflow
- Implement incremental loads
- Partition data in data lake
- Add indexes in Postgres
- Use columnar storage (Parquet)

### Can this handle large datasets?
Current setup handles ~1M rows comfortably. For larger:
- Add Spark for processing
- Use partitioned data lake
- Switch to columnar warehouse (Snowflake/BigQuery)
- Implement distributed processing

### How do I monitor performance?
- Airflow UI shows task duration
- `docker stats` shows resource usage
- Add custom metrics in Python code
- Use Postgres query logs

## Best Practices Questions

### Should I commit .env file?
No! Commit `.env.example` instead. Add `.env` to `.gitignore`.

### How do I handle secrets?
For production:
- Use AWS Secrets Manager
- Use environment variables
- Use Airflow Connections
- Never hardcode credentials

### How often should I run the pipeline?
Depends on your needs:
- Real-time: Use streaming (Kafka)
- Hourly: `schedule_interval='@hourly'`
- Daily: `schedule_interval='@daily'`
- Weekly: `schedule_interval='@weekly'`

### Should I test my code?
Yes! Add unit tests:
```python
# tests/test_transform.py
def test_clean_data():
    df = pd.DataFrame({'price': [-1, 10, 20]})
    result = clean_data(df)
    assert (result['price'] > 0).all()
```

Run with: `pytest tests/`

## Comparison Questions

### How is this different from Databricks?
Databricks is a managed platform. This project teaches the fundamentals that apply to any platform.

### How is this different from Fivetran/Airbyte?
Those are managed ELT tools. This teaches you to build pipelines from scratch, giving you deeper understanding.

### Should I use this in production?
This is a learning project. For production:
- Add proper error handling
- Implement monitoring
- Add authentication
- Use managed services
- Add data governance

## Community Questions

### Can I contribute?
Yes! See `CONTRIBUTING.md` for guidelines.

### Where can I get help?
1. Check documentation in this repo
2. Search GitHub issues
3. Create new issue with details
4. Join data engineering communities

### Can I share my modifications?
Absolutely! Fork the repo and share your improvements.

### Is there a Discord/Slack?
Check the GitHub repo for community links.

## Next Steps

Still have questions? Check:
- `README.md` - Project overview
- `SETUP_GUIDE.md` - Detailed setup
- `ARCHITECTURE.md` - System design
- `TESTING_GUIDE.md` - How to test
- `QUICK_REFERENCE.md` - Command cheat sheet

Or create an issue on GitHub!
