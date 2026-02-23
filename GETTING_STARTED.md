# Getting Started - Your First 15 Minutes

This guide will get you from zero to a running data pipeline in 15 minutes.

## Prerequisites Check (2 minutes)

Before starting, verify you have:

- [ ] Docker Desktop installed and running
- [ ] 8GB+ RAM available
- [ ] 10GB+ free disk space
- [ ] Internet connection

**Test Docker:**
```bash
docker --version
```
Should show: `Docker version 20.x.x` or higher

## Installation (5 minutes)

### Step 1: Get the Code
```bash
# Clone or download this repository
cd data-engineering-project
```

### Step 2: Start Services
```bash
# Windows
start.bat

# Mac/Linux
chmod +x start.sh
./start.sh
```

This will:
- Create configuration files
- Download Docker images (~2-3 GB)
- Start Airflow, Postgres, and MinIO
- Initialize databases

**Wait 2-3 minutes** for everything to start.

### Step 3: Verify Services
Open these URLs in your browser:

1. **Airflow**: http://localhost:8080
   - Login: `airflow` / `airflow`
   - You should see the Airflow dashboard

2. **MinIO**: http://localhost:9001
   - Login: `minioadmin` / `minioadmin`
   - You should see the MinIO console

✅ If both pages load, you're ready to go!

## Run Your First Pipeline (5 minutes)

### Step 1: Enable the DAG
1. Go to Airflow UI: http://localhost:8080
2. Find `sales_pipeline` in the DAG list
3. Toggle the switch on the left to **ON** (it will turn blue)

### Step 2: Trigger the Pipeline
1. Click the "Play" button (▶️) on the right
2. Select "Trigger DAG"
3. Click "Trigger" to confirm

### Step 3: Watch It Run
- You'll see 6 tasks appear in a graph
- Tasks will turn yellow (running) then green (success)
- This takes about 1-2 minutes

**All tasks green?** 🎉 Congratulations! Your pipeline works!

## Explore the Results (3 minutes)

### Check the Data Lake (MinIO)
1. Go to http://localhost:9001
2. Click on `datalake` bucket
3. You'll see three folders:
   - `raw/` - Original data
   - `clean/` - Cleaned data
   - `curated/` - Analytics-ready data

### Check the Warehouse (Postgres)
```bash
# Connect to Postgres
docker exec -it <postgres-container-id> psql -U airflow -d warehouse

# View your data
SELECT * FROM marts.fact_sales LIMIT 5;
SELECT * FROM marts.daily_revenue;
SELECT * FROM marts.top_products;

# Exit
\q
```

**Tip**: Get container ID with `docker ps | grep postgres`

## What Just Happened?

Your pipeline just:

1. ✅ **Ingested** raw sales data from CSV
2. ✅ **Cleaned** the data (fixed types, removed duplicates)
3. ✅ **Validated** data quality (checked for errors)
4. ✅ **Loaded** data into Postgres warehouse
5. ✅ **Transformed** data with dbt (created fact tables)
6. ✅ **Tested** the transformations

This is a complete, production-style data pipeline!

## What's Next?

### Beginner Path
1. **Understand the code**: Read through `dags/sales_pipeline.py`
2. **Modify the data**: Edit `data/orders.csv` and re-run
3. **Add a dbt model**: Create a new SQL file in `dbt/models/marts/`
4. **Read the docs**: Check out `ARCHITECTURE.md`

### Intermediate Path
1. **Add data quality checks**: Modify `src/quality/validate_sales.py`
2. **Create new transformations**: Add more dbt models
3. **Connect to an API**: Replace CSV with API ingestion
4. **Schedule changes**: Modify the DAG schedule

### Advanced Path
1. **Implement incremental loads**: Update load logic
2. **Add streaming**: Integrate Kafka
3. **Deploy to cloud**: Move to AWS/GCP/Azure
4. **Add monitoring**: Set up alerts and dashboards

## Common First-Time Issues

### "Services won't start"
```bash
# Stop everything
docker-compose down -v

# Start fresh
docker-compose up -d
```

### "DAG not appearing"
- Wait 30-60 seconds for Airflow to scan
- Refresh the page
- Check logs: `docker-compose logs airflow-scheduler`

### "Task failed"
- Click on the red task box
- Click "Log" to see error details
- Most common: wait for services to fully start

### "Can't access UI"
- Verify Docker is running: `docker ps`
- Check if port is in use: Try http://127.0.0.1:8080
- Restart Docker Desktop

## Quick Commands Reference

```bash
# View all services
docker-compose ps

# View logs
docker-compose logs -f airflow-scheduler

# Restart everything
docker-compose restart

# Stop everything
docker-compose down

# Start everything
docker-compose up -d
```

## Learning Path

### Week 1: Understand the Basics
- [ ] Run the pipeline successfully
- [ ] Understand each task in the DAG
- [ ] Explore the data lake layers
- [ ] Query the warehouse tables
- [ ] Read ARCHITECTURE.md

### Week 2: Make Changes
- [ ] Modify the sample data
- [ ] Add a new dbt model
- [ ] Create a custom data quality check
- [ ] Change the DAG schedule
- [ ] Add a new transformation

### Week 3: Extend the Project
- [ ] Add a new data source
- [ ] Implement incremental loads
- [ ] Create a dashboard
- [ ] Add email alerts
- [ ] Deploy to cloud (optional)

## Resources

### Documentation in This Repo
- `README.md` - Project overview
- `SETUP_GUIDE.md` - Detailed setup
- `ARCHITECTURE.md` - System design
- `TESTING_GUIDE.md` - How to test
- `QUICK_REFERENCE.md` - Command cheat sheet

### External Resources
- [Airflow Tutorial](https://airflow.apache.org/docs/apache-airflow/stable/tutorial.html)
- [dbt Learn](https://docs.getdbt.com/docs/introduction)
- [Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp)

## Get Help

1. **Check logs**: `docker-compose logs [service-name]`
2. **Read docs**: All guides are in this repo
3. **Search issues**: Check GitHub issues
4. **Ask questions**: Create a new issue

## Success Checklist

After your first run, you should have:

- [ ] All Docker containers running
- [ ] Airflow UI accessible
- [ ] MinIO console accessible
- [ ] Pipeline DAG enabled
- [ ] All 6 tasks completed successfully
- [ ] Data in MinIO (raw/clean/curated)
- [ ] Tables in Postgres warehouse
- [ ] dbt models built and tested

**All checked?** You're ready to start learning data engineering! 🚀

## Next Steps

1. Read `ARCHITECTURE.md` to understand the system
2. Review `dags/sales_pipeline.py` to see the workflow
3. Explore `dbt/models/` to understand transformations
4. Try modifying the data and re-running
5. Start building your own features!

---

**Need help?** Check `SETUP_GUIDE.md` for detailed troubleshooting.

**Ready to dive deeper?** Read `ARCHITECTURE.md` for system design details.

**Want to extend?** See `CONTRIBUTING.md` for how to add features.
