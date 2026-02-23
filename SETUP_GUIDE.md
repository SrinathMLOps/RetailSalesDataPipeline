# Complete Setup Guide

## Prerequisites

Before starting, ensure you have:

- **Docker Desktop** (4.0+)
  - Windows: https://docs.docker.com/desktop/install/windows-install/
  - Mac: https://docs.docker.com/desktop/install/mac-install/
  - Linux: https://docs.docker.com/desktop/install/linux-install/
  
- **Git** (2.0+)
  - Download: https://git-scm.com/downloads

- **System Requirements**
  - 8GB RAM minimum (16GB recommended)
  - 10GB free disk space
  - Internet connection for Docker images

## Step-by-Step Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd data-engineering-project
```

### 2. Create Environment File

```bash
# Windows (PowerShell)
copy .env.example .env

# Mac/Linux
cp .env.example .env
```

The default values in `.env.example` work out of the box. No changes needed for local development.

### 3. Start Docker Services

```bash
docker-compose up -d
```

This will:
- Download required Docker images (~2-3 GB)
- Start Airflow, Postgres, and MinIO
- Initialize Airflow database
- Create default admin user

**Wait 2-3 minutes** for all services to start.

### 4. Verify Services

Check all containers are running:

```bash
docker-compose ps
```

You should see:
- `airflow-webserver` (healthy)
- `airflow-scheduler` (healthy)
- `postgres` (healthy)
- `minio` (running)

### 5. Access Web Interfaces

Open in your browser:

| Service | URL | Username | Password |
|---------|-----|----------|----------|
| Airflow | http://localhost:8080 | airflow | airflow |
| MinIO Console | http://localhost:9001 | minioadmin | minioadmin |

### 6. Trigger the Pipeline

1. Go to Airflow UI: http://localhost:8080
2. Login with `airflow` / `airflow`
3. Find the `sales_pipeline` DAG
4. Toggle it ON (switch on the left)
5. Click the "Play" button → "Trigger DAG"

### 7. Monitor Execution

Watch the DAG run in real-time:
- Green = Success
- Red = Failed
- Yellow = Running

Click on task boxes to see logs.

### 8. Verify Results

#### Check MinIO (Data Lake)
1. Go to http://localhost:9001
2. Login with `minioadmin` / `minioadmin`
3. Navigate to `datalake` bucket
4. You should see folders: `raw/`, `clean/`, `curated/`

#### Check Postgres (Warehouse)
```bash
# Connect to Postgres
docker exec -it <postgres-container-id> psql -U airflow -d warehouse

# View tables
\dt staging.*
\dt marts.*

# Query data
SELECT * FROM staging.stg_orders LIMIT 5;
SELECT * FROM marts.fact_sales LIMIT 5;
SELECT * FROM marts.daily_revenue;
```

## Troubleshooting

### Services Won't Start

```bash
# Stop everything
docker-compose down -v

# Remove old volumes
docker volume prune

# Start fresh
docker-compose up -d
```

### Airflow DAG Not Appearing

- Wait 30-60 seconds for Airflow to scan DAGs folder
- Check scheduler logs: `docker-compose logs airflow-scheduler`
- Verify DAG file has no syntax errors

### Permission Errors (Linux/Mac)

```bash
# Set correct permissions
mkdir -p ./logs ./plugins
chmod -R 777 ./logs ./plugins

# Set AIRFLOW_UID
echo "AIRFLOW_UID=$(id -u)" >> .env
```

### Pipeline Fails

1. Click on failed task in Airflow UI
2. View logs
3. Common issues:
   - MinIO bucket not created → Check MinIO console
   - Postgres connection → Verify container is healthy
   - Python dependencies → Check airflow-init logs

### Reset Everything

```bash
# Nuclear option: delete everything and start over
docker-compose down -v
docker system prune -a
docker-compose up -d
```

## Development Workflow

### Modify DAG

1. Edit `dags/sales_pipeline.py`
2. Wait 30 seconds for Airflow to reload
3. Trigger DAG again

### Modify dbt Models

1. Edit files in `dbt/models/`
2. Test locally:
```bash
docker exec -it <airflow-scheduler-container> bash
cd /opt/airflow/dbt
dbt run --profiles-dir .
dbt test --profiles-dir .
```

### Add New Data

1. Update `data/orders.csv`
2. Trigger pipeline
3. New data flows through all layers

## Next Steps

Once everything works:

1. **Customize the data**: Add your own CSV or connect to an API
2. **Add more transformations**: Create new dbt models
3. **Schedule changes**: Modify `schedule_interval` in DAG
4. **Add alerts**: Configure email/Slack notifications
5. **Create dashboards**: Connect Metabase or Tableau to Postgres
6. **Deploy to cloud**: Move to AWS/GCP/Azure

## Useful Commands

```bash
# View logs
docker-compose logs -f airflow-scheduler
docker-compose logs -f airflow-webserver

# Restart services
docker-compose restart

# Stop services
docker-compose down

# Stop and remove volumes
docker-compose down -v

# Access Airflow CLI
docker exec -it <airflow-scheduler-container> airflow dags list

# Access Postgres CLI
docker exec -it <postgres-container> psql -U airflow -d warehouse
```

## Getting Help

- Check logs first: `docker-compose logs <service-name>`
- Airflow docs: https://airflow.apache.org/docs/
- dbt docs: https://docs.getdbt.com/
- MinIO docs: https://min.io/docs/
