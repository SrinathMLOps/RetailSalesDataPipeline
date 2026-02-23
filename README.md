# 🚀 Retail Sales Data Pipeline

A beginner-friendly, production-style data engineering project demonstrating a complete ETL pipeline with data lake layers, warehouse transformations, orchestration, and data quality checks.

> **Perfect for**: Learning data engineering, building portfolio projects, interview preparation

## 🎯 Quick Links

- **New to this?** Start with [GETTING_STARTED.md](GETTING_STARTED.md) (15 minutes)
- **Need help?** Check [FAQ.md](FAQ.md)
- **Want details?** Read [ARCHITECTURE.md](ARCHITECTURE.md)
- **Commands?** See [QUICK_REFERENCE.md](QUICK_REFERENCE.md)
- **Testing?** Follow [TESTING_GUIDE.md](TESTING_GUIDE.md)

## 📊 Architecture

```
CSV/API → Airflow → MinIO (Data Lake) → Postgres (Warehouse) → dbt → Dashboard
          ↓         ↓                      ↓
       Schedule   Raw/Clean/Curated    fact_sales
```

## What This Project Does

1. **Ingests** raw sales data (CSV)
2. **Cleans** and validates data through lake layers (raw → clean → curated)
3. **Loads** into Postgres warehouse
4. **Transforms** using dbt (fact tables, aggregations)
5. **Orchestrates** with Airflow (daily schedule)
6. **Monitors** data quality at each stage

## Tech Stack

- **Orchestration**: Apache Airflow
- **Data Lake**: MinIO (S3-compatible)
- **Warehouse**: PostgreSQL
- **Transformations**: dbt
- **Containerization**: Docker
- **Language**: Python 3.10+

## Prerequisites

- Docker Desktop installed
- Python 3.10+
- Git
- 8GB RAM minimum

## Quick Start

1. **Clone and setup**
```bash
git clone <your-repo>
cd data-engineering-project
```

2. **Create environment file**
```bash
cp .env.example .env
```

3. **Start all services**
```bash
docker-compose up -d
```

4. **Access services**
- Airflow UI: http://localhost:8080 (user: `airflow`, password: `airflow`)
- MinIO Console: http://localhost:9001 (user: `minioadmin`, password: `minioadmin`)
- Postgres: localhost:5432 (user: `airflow`, password: `airflow`, db: `warehouse`)

5. **Trigger the pipeline**
- Go to Airflow UI
- Enable the `sales_pipeline` DAG
- Click "Trigger DAG"

## Project Structure

```
data-engineering-project/
├── docker-compose.yml          # All services
├── .env                        # Environment variables
├── dags/
│   └── sales_pipeline.py       # Airflow DAG
├── src/
│   ├── ingest/
│   │   └── ingest_sales.py     # Pull raw data
│   ├── transform/
│   │   └── clean_sales.py      # Clean data
│   ├── quality/
│   │   └── validate_sales.py   # Data quality checks
│   └── load/
│       └── load_to_postgres.py # Load to warehouse
├── dbt/
│   ├── models/
│   │   ├── staging/
│   │   │   └── stg_orders.sql
│   │   ├── marts/
│   │   │   ├── fact_sales.sql
│   │   │   ├── daily_revenue.sql
│   │   │   └── top_products.sql
│   │   └── schema.yml
│   └── dbt_project.yml
├── data/
│   └── orders.csv              # Sample data
└── requirements.txt
```

## Data Flow

### Layer 1: RAW
- Original CSV stored as-is in MinIO
- No transformations

### Layer 2: CLEAN
- Convert data types
- Handle missing values
- Remove duplicates
- Fix invalid data

### Layer 3: CURATED
- Calculate derived fields (total_amount)
- Standardize values
- Select final columns
- Analytics-ready

### Layer 4: WAREHOUSE
- Load into Postgres staging tables
- dbt transforms into fact/dimension tables

## Data Quality Checks

- No nulls in `order_id`
- `price > 0`
- `quantity >= 1`
- Valid `order_date`
- No duplicate primary keys

Pipeline fails if checks don't pass.

## dbt Models

- `stg_orders`: Staging layer
- `fact_sales`: Core sales fact table
- `daily_revenue`: Aggregated daily metrics
- `top_products`: Product performance

## Monitoring

- Airflow UI shows task status
- Logs for each pipeline stage
- Row counts tracked
- Email alerts on failure (configurable)

## Next Steps

- Add incremental loads
- Connect to real API
- Add Kafka streaming
- Create Metabase dashboards
- Add more dimension tables
- Implement SCD Type 2

## Troubleshooting

**Services won't start:**
```bash
docker-compose down -v
docker-compose up -d
```

**Airflow DAG not appearing:**
- Wait 30 seconds for Airflow to scan
- Check logs: `docker-compose logs airflow-scheduler`

**Connection errors:**
- Ensure all containers are running: `docker-compose ps`
- Check network: `docker network ls`

## License

MIT


## 📚 Complete Documentation Index

### Getting Started
- **[GETTING_STARTED.md](GETTING_STARTED.md)** - Your first 15 minutes with the project
- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed setup and troubleshooting
- **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Command cheat sheet

### Understanding the Project
- **[ARCHITECTURE.md](ARCHITECTURE.md)** - System design and data flow
- **[PIPELINE_FLOW.md](docs/PIPELINE_FLOW.md)** - Visual diagrams and flow charts
- **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Complete project overview

### Working with the Project
- **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - How to test everything
- **[CONTRIBUTING.md](CONTRIBUTING.md)** - How to extend and modify
- **[FAQ.md](FAQ.md)** - Frequently asked questions
- **[CHECKLIST.md](CHECKLIST.md)** - Track your progress

### Showcasing Your Work
- **[PROJECT_SHOWCASE.md](PROJECT_SHOWCASE.md)** - Portfolio presentation guide

## 🗂️ Project Structure

```
data-engineering-project/
├── 📄 Documentation (10 comprehensive guides)
│   ├── README.md                    # You are here
│   ├── GETTING_STARTED.md           # 15-minute quick start
│   ├── SETUP_GUIDE.md               # Detailed setup
│   ├── ARCHITECTURE.md              # System design
│   ├── TESTING_GUIDE.md             # Testing procedures
│   ├── QUICK_REFERENCE.md           # Command reference
│   ├── CONTRIBUTING.md              # Extension guide
│   ├── PROJECT_SHOWCASE.md          # Portfolio guide
│   ├── FAQ.md                       # Common questions
│   ├── CHECKLIST.md                 # Progress tracker
│   └── PROJECT_SUMMARY.md           # Complete overview
│
├── 🐳 Infrastructure
│   ├── docker-compose.yml           # Service orchestration
│   ├── .env.example                 # Environment template
│   ├── init-db.sql                  # Database initialization
│   ├── requirements.txt             # Python dependencies
│   ├── start.sh / start.bat         # Quick start scripts
│   └── .gitignore                   # Git configuration
│
├── 📊 Pipeline Code
│   ├── dags/
│   │   └── sales_pipeline.py        # Airflow DAG (6 tasks)
│   │
│   ├── src/
│   │   ├── ingest/
│   │   │   └── ingest_sales.py      # Data ingestion
│   │   ├── transform/
│   │   │   └── clean_sales.py       # Data cleaning & curation
│   │   ├── quality/
│   │   │   └── validate_sales.py    # Data quality checks
│   │   └── load/
│   │       └── load_to_postgres.py  # Warehouse loading
│   │
│   └── dbt/
│       ├── dbt_project.yml          # dbt configuration
│       ├── profiles.yml             # Connection settings
│       └── models/
│           ├── staging/
│           │   └── stg_orders.sql   # Staging layer
│           └── marts/
│               ├── fact_sales.sql   # Core fact table
│               ├── daily_revenue.sql
│               ├── top_products.sql
│               └── revenue_by_country.sql
│
└── 📁 Data
    └── data/
        └── orders.csv               # Sample dataset (15 rows)
```

## 🎓 Learning Path

### Week 1: Foundation
1. Complete [GETTING_STARTED.md](GETTING_STARTED.md)
2. Run the pipeline successfully
3. Read [ARCHITECTURE.md](ARCHITECTURE.md)
4. Explore the code

### Week 2: Hands-On
1. Modify sample data
2. Create new dbt model
3. Add data quality check
4. Follow [TESTING_GUIDE.md](TESTING_GUIDE.md)

### Week 3: Advanced
1. Connect to API
2. Implement incremental loads
3. Create dashboard
4. Prepare portfolio with [PROJECT_SHOWCASE.md](PROJECT_SHOWCASE.md)

## 🎯 What You'll Learn

- ✅ ETL/ELT pipeline design
- ✅ Data lake architecture (medallion pattern)
- ✅ Data warehouse modeling
- ✅ Workflow orchestration with Airflow
- ✅ SQL transformations with dbt
- ✅ Data quality validation
- ✅ Docker containerization
- ✅ Best practices and documentation

## 🏆 Success Metrics

After completing this project, you'll be able to:
- Build end-to-end data pipelines
- Design data lake architectures
- Write production-quality ETL code
- Use industry-standard tools (Airflow, dbt, Docker)
- Implement data quality checks
- Create portfolio-ready projects
- Interview for data engineering roles

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how to extend this project.

## 📞 Support

- **Documentation**: All guides in this repository
- **Issues**: Create a GitHub issue
- **Questions**: Check [FAQ.md](FAQ.md) first

## 📄 License

MIT License - See [LICENSE](LICENSE) for details

---

**Built with ❤️ for aspiring data engineers**

⭐ Star this repo if you find it helpful!
