# Project Showcase

Use this document to showcase your project in your portfolio, resume, or GitHub.

## Project Summary

**Retail Sales Data Pipeline** - A production-style data engineering project demonstrating end-to-end ETL pipeline design, implementation, and orchestration.

## Key Achievements

✅ Built complete data pipeline from scratch  
✅ Implemented 3-layer data lake architecture (RAW/CLEAN/CURATED)  
✅ Automated daily ETL workflows with Apache Airflow  
✅ Created data warehouse with dimensional modeling  
✅ Implemented data quality checks and validation  
✅ Built analytics-ready datasets with dbt transformations  
✅ Containerized entire stack with Docker  

## Technical Skills Demonstrated

### Data Engineering
- ETL/ELT pipeline design
- Data lake architecture (medallion pattern)
- Data warehouse modeling
- Data quality & validation
- Workflow orchestration

### Technologies
- **Orchestration**: Apache Airflow
- **Data Lake**: MinIO (S3-compatible)
- **Warehouse**: PostgreSQL
- **Transformations**: dbt (data build tool)
- **Containerization**: Docker & Docker Compose
- **Languages**: Python, SQL

### Best Practices
- Version control (Git)
- Environment configuration
- Logging & monitoring
- Error handling
- Documentation
- Modular code structure

## Architecture Highlights

```
CSV → Airflow → MinIO (RAW → CLEAN → CURATED) → Postgres → dbt → Analytics
```

### Data Lake Layers
1. **RAW**: Immutable source data
2. **CLEAN**: Validated, typed data
3. **CURATED**: Analytics-ready datasets

### Pipeline Stages
1. **Ingest**: Pull data from source
2. **Transform**: Clean and enrich data
3. **Validate**: Run quality checks
4. **Load**: Store in warehouse
5. **Model**: Create fact/dimension tables
6. **Test**: Validate transformations

## Sample Outputs

### Fact Table (fact_sales)
```sql
SELECT * FROM marts.fact_sales LIMIT 3;
```
| order_id | customer_id | product | price | quantity | total_amount | order_date | country |
|----------|-------------|---------|-------|----------|--------------|------------|---------|
| 1001 | C001 | Laptop | 899.99 | 1 | 899.99 | 2024-01-15 | USA |
| 1002 | C002 | Mouse | 25.50 | 2 | 51.00 | 2024-01-15 | Canada |

### Daily Revenue
```sql
SELECT * FROM marts.daily_revenue;
```
| order_date | total_orders | unique_customers | total_revenue |
|------------|--------------|------------------|---------------|
| 2024-01-15 | 2 | 2 | 950.99 |
| 2024-01-16 | 2 | 2 | 374.99 |

### Top Products
```sql
SELECT * FROM marts.top_products;
```
| product | total_orders | total_revenue |
|---------|--------------|---------------|
| Laptop | 5 | 4499.95 |
| Monitor | 3 | 899.97 |

## What I Learned

1. **Pipeline Design**: How to structure data flows through multiple layers
2. **Data Quality**: Importance of validation at each stage
3. **Orchestration**: Managing dependencies and scheduling with Airflow
4. **SQL Transformations**: Using dbt for maintainable analytics code
5. **Containerization**: Deploying multi-service applications with Docker
6. **Best Practices**: Logging, error handling, documentation

## Future Enhancements

- [ ] Add incremental loads (CDC)
- [ ] Connect to real-time API
- [ ] Implement streaming with Kafka
- [ ] Add data catalog (DataHub)
- [ ] Create dashboards (Metabase/Tableau)
- [ ] Deploy to cloud (AWS/GCP/Azure)
- [ ] Add CI/CD pipeline
- [ ] Implement data lineage tracking

## How to Run

```bash
# Clone repository
git clone <your-repo>
cd data-engineering-project

# Start services
docker-compose up -d

# Access Airflow UI
open http://localhost:8080

# Trigger pipeline
# (Enable and trigger 'sales_pipeline' DAG in UI)
```

## Screenshots

### Airflow DAG
![Airflow DAG](docs/images/airflow-dag.png)
*Automated pipeline with 6 sequential tasks*

### MinIO Data Lake
![MinIO Console](docs/images/minio-console.png)
*Three-layer data lake structure*

### dbt Lineage
![dbt Lineage](docs/images/dbt-lineage.png)
*Data transformation dependencies*

## Repository Structure

```
data-engineering-project/
├── dags/                   # Airflow DAGs
├── src/                    # Python ETL code
│   ├── ingest/
│   ├── transform/
│   ├── quality/
│   └── load/
├── dbt/                    # dbt models & tests
│   └── models/
│       ├── staging/
│       └── marts/
├── docker-compose.yml      # Service orchestration
└── README.md              # Documentation
```

## Contact

- GitHub: [your-github]
- LinkedIn: [your-linkedin]
- Email: [your-email]

---

**Note**: This is a learning project demonstrating data engineering concepts. It's designed to be beginner-friendly while following industry best practices.
