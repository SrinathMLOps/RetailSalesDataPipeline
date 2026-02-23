@echo off
echo Starting Retail Sales Data Pipeline...
echo.

REM Check if Docker is running
docker info >nul 2>&1
if errorlevel 1 (
    echo Docker is not running. Please start Docker Desktop first.
    exit /b 1
)

REM Create .env if it doesn't exist
if not exist .env (
    echo Creating .env file...
    copy .env.example .env
)

REM Create necessary directories
echo Creating directories...
if not exist logs mkdir logs
if not exist plugins mkdir plugins
if not exist data mkdir data

REM Start services
echo Starting Docker services...
docker-compose up -d

echo.
echo Waiting for services to be ready (this may take 2-3 minutes)...
timeout /t 30 /nobreak >nul

REM Check service health
echo.
echo Checking service status...
docker-compose ps

echo.
echo Setup complete!
echo.
echo Access your services:
echo    Airflow UI:    http://localhost:8080 (airflow/airflow)
echo    MinIO Console: http://localhost:9001 (minioadmin/minioadmin)
echo    Postgres:      localhost:5432 (airflow/airflow)
echo.
echo Next steps:
echo    1. Open Airflow UI: http://localhost:8080
echo    2. Enable the 'sales_pipeline' DAG
echo    3. Click 'Trigger DAG' to run the pipeline
echo.
echo For detailed instructions, see SETUP_GUIDE.md
