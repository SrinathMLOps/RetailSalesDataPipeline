"""
Load curated data to Postgres warehouse
"""
import os
import boto3
import pandas as pd
import psycopg2
from io import BytesIO
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_s3_client():
    """Get MinIO S3 client"""
    return boto3.client(
        's3',
        endpoint_url='http://minio:9000',
        aws_access_key_id=os.getenv('MINIO_ACCESS_KEY', 'minioadmin'),
        aws_secret_access_key=os.getenv('MINIO_SECRET_KEY', 'minioadmin')
    )


def read_from_minio(bucket, key):
    """Read CSV from MinIO"""
    s3_client = get_s3_client()
    obj = s3_client.get_object(Bucket=bucket, Key=key)
    return pd.read_csv(BytesIO(obj['Body'].read()))


def get_db_connection():
    """Get Postgres connection"""
    return psycopg2.connect(
        host=os.getenv('POSTGRES_HOST', 'postgres'),
        port=os.getenv('POSTGRES_PORT', '5432'),
        database='warehouse',
        user=os.getenv('POSTGRES_USER', 'airflow'),
        password=os.getenv('POSTGRES_PASSWORD', 'airflow')
    )


def create_staging_table(conn):
    """Create staging table if not exists"""
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS staging.stg_orders (
        order_id VARCHAR(50) PRIMARY KEY,
        customer_id VARCHAR(50),
        product VARCHAR(100),
        price DECIMAL(10, 2),
        quantity INTEGER,
        total_amount DECIMAL(10, 2),
        order_date DATE,
        country VARCHAR(50),
        loaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
    
    with conn.cursor() as cur:
        cur.execute(create_table_sql)
        conn.commit()
    logger.info("Staging table created/verified")


def load_to_postgres():
    """Main load function"""
    bucket = 'datalake'
    date_str = datetime.now().strftime('%Y%m%d')
    curated_key = f"curated/orders/{date_str}/orders.csv"
    
    logger.info(f"Loading data from {curated_key}")
    df = read_from_minio(bucket, curated_key)
    
    # Connect to Postgres
    conn = get_db_connection()
    
    # Create table
    create_staging_table(conn)
    
    # Truncate and load (full refresh for simplicity)
    with conn.cursor() as cur:
        cur.execute("TRUNCATE TABLE staging.stg_orders;")
        logger.info("Truncated staging table")
        
        # Insert data
        for _, row in df.iterrows():
            cur.execute("""
                INSERT INTO staging.stg_orders 
                (order_id, customer_id, product, price, quantity, total_amount, order_date, country)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (order_id) DO UPDATE SET
                    customer_id = EXCLUDED.customer_id,
                    product = EXCLUDED.product,
                    price = EXCLUDED.price,
                    quantity = EXCLUDED.quantity,
                    total_amount = EXCLUDED.total_amount,
                    order_date = EXCLUDED.order_date,
                    country = EXCLUDED.country;
            """, (
                row['order_id'], row['customer_id'], row['product'],
                row['price'], row['quantity'], row['total_amount'],
                row['order_date'], row['country']
            ))
        
        conn.commit()
    
    logger.info(f"Loaded {len(df)} rows to staging.stg_orders")
    conn.close()
    return len(df)


if __name__ == "__main__":
    load_to_postgres()
