"""
Clean and transform raw data (RAW → CLEAN → CURATED)
"""
import os
import boto3
import pandas as pd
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


def write_to_minio(df, bucket, key):
    """Write CSV to MinIO"""
    s3_client = get_s3_client()
    csv_buffer = BytesIO()
    df.to_csv(csv_buffer, index=False)
    csv_buffer.seek(0)
    s3_client.put_object(Bucket=bucket, Key=key, Body=csv_buffer.getvalue())
    logger.info(f"Written to s3://{bucket}/{key}")


def clean_data(df):
    """CLEAN layer: Fix data types, handle nulls, remove duplicates"""
    logger.info(f"Raw data shape: {df.shape}")
    
    # Convert data types
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['price'] = pd.to_numeric(df['price'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce')
    
    # Handle missing values
    df = df.dropna(subset=['order_id', 'customer_id', 'product'])
    df['price'] = df['price'].fillna(0)
    df['quantity'] = df['quantity'].fillna(1)
    
    # Remove duplicates
    df = df.drop_duplicates(subset=['order_id'])
    
    # Fix invalid data
    df = df[df['price'] > 0]
    df = df[df['quantity'] >= 1]
    
    logger.info(f"Clean data shape: {df.shape}")
    return df


def curate_data(df):
    """CURATED layer: Add derived fields, standardize values"""
    
    # Calculate total amount
    df['total_amount'] = df['price'] * df['quantity']
    
    # Standardize country names
    country_mapping = {
        'USA': 'United States',
        'UK': 'United Kingdom'
    }
    df['country'] = df['country'].replace(country_mapping)
    
    # Select final columns
    df = df[[
        'order_id', 'customer_id', 'product', 'price', 
        'quantity', 'total_amount', 'order_date', 'country'
    ]]
    
    logger.info(f"Curated data shape: {df.shape}")
    return df


def transform_sales_data():
    """Main transformation function"""
    bucket = 'datalake'
    date_str = datetime.now().strftime('%Y%m%d')
    
    # Read RAW data
    raw_key = f"raw/orders/{date_str}/orders.csv"
    logger.info(f"Reading from {raw_key}")
    df_raw = read_from_minio(bucket, raw_key)
    
    # CLEAN layer
    df_clean = clean_data(df_raw)
    clean_key = f"clean/orders/{date_str}/orders.csv"
    write_to_minio(df_clean, bucket, clean_key)
    
    # CURATED layer
    df_curated = curate_data(df_clean)
    curated_key = f"curated/orders/{date_str}/orders.csv"
    write_to_minio(df_curated, bucket, curated_key)
    
    logger.info("Transformation complete")
    return curated_key


if __name__ == "__main__":
    transform_sales_data()
