#!/bin/bash

echo "🚀 Starting Retail Sales Data Pipeline..."
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker is not running. Please start Docker Desktop first."
    exit 1
fi

# Create .env if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
fi

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p logs plugins data

# Start services
echo "🐳 Starting Docker services..."
docker-compose up -d

echo ""
echo "⏳ Waiting for services to be ready (this may take 2-3 minutes)..."
sleep 30

# Check service health
echo ""
echo "🔍 Checking service status..."
docker-compose ps

echo ""
echo "✅ Setup complete!"
echo ""
echo "📊 Access your services:"
echo "   Airflow UI:    http://localhost:8080 (airflow/airflow)"
echo "   MinIO Console: http://localhost:9001 (minioadmin/minioadmin)"
echo "   Postgres:      localhost:5432 (airflow/airflow)"
echo ""
echo "🎯 Next steps:"
echo "   1. Open Airflow UI: http://localhost:8080"
echo "   2. Enable the 'sales_pipeline' DAG"
echo "   3. Click 'Trigger DAG' to run the pipeline"
echo ""
echo "📖 For detailed instructions, see SETUP_GUIDE.md"
