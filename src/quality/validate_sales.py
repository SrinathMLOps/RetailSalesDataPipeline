"""
Data quality validation checks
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


def validate_no_nulls(df, column):
    """Check for null values"""
    null_count = df[column].isnull().sum()
    if null_count > 0:
        raise ValueError(f"Found {null_count} null values in {column}")
    logger.info(f"✓ No nulls in {column}")


def validate_positive(df, column):
    """Check for positive values"""
    invalid_count = (df[column] <= 0).sum()
    if invalid_count > 0:
        raise ValueError(f"Found {invalid_count} non-positive values in {column}")
    logger.info(f"✓ All {column} values are positive")


def validate_no_duplicates(df, column):
    """Check for duplicates"""
    dup_count = df[column].duplicated().sum()
    if dup_count > 0:
        raise ValueError(f"Found {dup_count} duplicate values in {column}")
    logger.info(f"✓ No duplicates in {column}")


def validate_date_format(df, column):
    """Check date format"""
    try:
        pd.to_datetime(df[column])
        logger.info(f"✓ Valid date format in {column}")
    except Exception as e:
        raise ValueError(f"Invalid date format in {column}: {e}")


def validate_sales_data():
    """Run all data quality checks"""
    bucket = 'datalake'
    date_str = datetime.now().strftime('%Y%m%d')
    curated_key = f"curated/orders/{date_str}/orders.csv"
    
    logger.info(f"Starting data quality checks on {curated_key}")
    df = read_from_minio(bucket, curated_key)
    
    logger.info(f"Total rows: {len(df)}")
    
    # Run checks
    validate_no_nulls(df, 'order_id')
    validate_no_nulls(df, 'customer_id')
    validate_no_nulls(df, 'product')
    validate_positive(df, 'price')
    validate_positive(df, 'quantity')
    validate_positive(df, 'total_amount')
    validate_no_duplicates(df, 'order_id')
    validate_date_format(df, 'order_date')
    
    logger.info("✓ All data quality checks passed!")
    return True


if __name__ == "__main__":
    validate_sales_data()
