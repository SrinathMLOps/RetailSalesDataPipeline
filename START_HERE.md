# 👋 START HERE

Welcome to your **Retail Sales Data Pipeline** project!

## 🎉 What You Have

A complete, production-style data engineering project with:
- ✅ **42 files** ready to use
- ✅ **6-task pipeline** (Ingest → Transform → Validate → Load → dbt)
- ✅ **3-layer data lake** (RAW → CLEAN → CURATED)
- ✅ **4 dbt models** (fact tables + aggregations)
- ✅ **12 documentation guides** (everything explained)
- ✅ **7 technologies** (Airflow, MinIO, Postgres, dbt, Docker, Python, SQL)

## 🚀 Get Started in 3 Steps

### Step 1: Start Services (2 minutes)
```bash
# Windows
start.bat

# Mac/Linux
chmod +x start.sh
./start.sh
```

### Step 2: Access Airflow (1 minute)
1. Open http://localhost:8080
2. Login: `airflow` / `airflow`
3. Enable `sales_pipeline` DAG
4. Click "Trigger DAG"

### Step 3: Watch It Run (2 minutes)
- All 6 tasks will turn green
- Data flows through RAW → CLEAN → CURATED → Warehouse
- Check results in MinIO and Postgres

**Total time: 5 minutes to a working pipeline!** 🎊

## 📖 What to Read Next

### If you're brand new:
👉 **[GETTING_STARTED.md](GETTING_STARTED.md)** - Your first 15 minutes

### If you want to understand the system:
👉 **[ARCHITECTURE.md](ARCHITECTURE.md)** - How everything works

### If you need quick commands:
👉 **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Command cheat sheet

### If you have questions:
👉 **[FAQ.md](FAQ.md)** - Common questions answered

### If you want to test:
👉 **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - Testing procedures

### If you want to extend:
👉 **[CONTRIBUTING.md](CONTRIBUTING.md)** - How to add features

### If you want to showcase:
👉 **[PROJECT_SHOWCASE.md](PROJECT_SHOWCASE.md)** - Portfolio guide

## 🎯 Quick Access

| Service | URL | Credentials |
|---------|-----|-------------|
| **Airflow** | http://localhost:8080 | airflow / airflow |
| **MinIO** | http://localhost:9001 | minioadmin / minioadmin |
| **Postgres** | localhost:5432 | airflow / airflow / warehouse |

## 📊 What This Pipeline Does

```
1. INGEST     → Pulls CSV data to MinIO (RAW layer)
2. TRANSFORM  → Cleans data (CLEAN layer)
3. TRANSFORM  → Enriches data (CURATED layer)
4. VALIDATE   → Checks data quality
5. LOAD       → Loads to Postgres warehouse
6. DBT RUN    → Creates fact/dimension tables
7. DBT TEST   → Validates transformations
```

## 🗂️ File Organization

```
📁 Root
├── 📄 12 Documentation Files (*.md)
├── 🐳 Docker Setup (docker-compose.yml, .env.example)
├── 📊 dags/ - Airflow pipeline
├── 🐍 src/ - Python ETL code
├── 🔄 dbt/ - SQL transformations
└── 📁 data/ - Sample data
```

## ✅ Success Checklist

- [ ] Services started successfully
- [ ] Airflow UI accessible
- [ ] Pipeline triggered and completed
- [ ] Data in MinIO (raw/clean/curated)
- [ ] Tables in Postgres warehouse
- [ ] Read GETTING_STARTED.md

## 🆘 Need Help?

### Services won't start?
```bash
docker-compose down -v
docker-compose up -d
```

### DAG not appearing?
Wait 30 seconds and refresh Airflow UI

### Task failed?
Click on the red task box → View logs

### More help?
Check **[SETUP_GUIDE.md](SETUP_GUIDE.md)** for detailed troubleshooting

## 🎓 Learning Path

1. **Day 1**: Run the pipeline, explore the UI
2. **Day 2**: Read documentation, understand code
3. **Day 3**: Modify data, add features
4. **Week 2**: Extend with new capabilities
5. **Week 3**: Deploy to cloud, add monitoring

## 🌟 What Makes This Special

- **Beginner-Friendly**: Clear docs, simple examples
- **Production-Style**: Real architecture patterns
- **Complete**: Nothing missing, ready to run
- **Well-Documented**: 12 comprehensive guides
- **Extensible**: Easy to add features
- **Free**: No cloud costs
- **Modern**: Current tools and practices

## 🎯 Your Next Action

👉 **Run this command now:**

```bash
# Windows
start.bat

# Mac/Linux
./start.sh
```

Then open http://localhost:8080 and trigger the pipeline!

## 📚 All Documentation

1. **[README.md](README.md)** - Project overview
2. **[GETTING_STARTED.md](GETTING_STARTED.md)** - Quick start (15 min)
3. **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Detailed setup
4. **[ARCHITECTURE.md](ARCHITECTURE.md)** - System design
5. **[TESTING_GUIDE.md](TESTING_GUIDE.md)** - How to test
6. **[QUICK_REFERENCE.md](QUICK_REFERENCE.md)** - Commands
7. **[CONTRIBUTING.md](CONTRIBUTING.md)** - How to extend
8. **[PROJECT_SHOWCASE.md](PROJECT_SHOWCASE.md)** - Portfolio
9. **[PROJECT_SUMMARY.md](PROJECT_SUMMARY.md)** - Overview
10. **[FAQ.md](FAQ.md)** - Questions
11. **[CHECKLIST.md](CHECKLIST.md)** - Progress tracker
12. **[PIPELINE_FLOW.md](docs/PIPELINE_FLOW.md)** - Visual diagrams

## 🎊 You're Ready!

Everything you need is here. Time to build something amazing!

**Start with**: Run `start.bat` or `start.sh` now! 🚀

---

**Questions?** → [FAQ.md](FAQ.md)  
**Stuck?** → [SETUP_GUIDE.md](SETUP_GUIDE.md)  
**Ready to learn?** → [GETTING_STARTED.md](GETTING_STARTED.md)
