"""
Ingest raw sales data and store in MinIO (RAW layer)
"""
import os
import boto3
from datetime import datetime
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def upload_to_minio(file_path, bucket_name='datalake', object_name=None):
    """Upload file to MinIO RAW layer"""
    
    if object_name is None:
        object_name = f"raw/orders/{datetime.now().strftime('%Y%m%d')}/orders.csv"
    
    # MinIO client (S3-compatible)
    s3_client = boto3.client(
        's3',
        endpoint_url='http://minio:9000',
        aws_access_key_id=os.getenv('MINIO_ACCESS_KEY', 'minioadmin'),
        aws_secret_access_key=os.getenv('MINIO_SECRET_KEY', 'minioadmin')
    )
    
    # Create bucket if not exists
    try:
        s3_client.head_bucket(Bucket=bucket_name)
    except:
        s3_client.create_bucket(Bucket=bucket_name)
        logger.info(f"Created bucket: {bucket_name}")
    
    # Upload file
    s3_client.upload_file(file_path, bucket_name, object_name)
    logger.info(f"Uploaded {file_path} to s3://{bucket_name}/{object_name}")
    
    return object_name


def ingest_sales_data():
    """Main ingestion function"""
    source_file = '/opt/airflow/data/orders.csv'
    
    logger.info("Starting data ingestion...")
    object_name = upload_to_minio(source_file)
    logger.info(f"Ingestion complete: {object_name}")
    
    return object_name


if __name__ == "__main__":
    ingest_sales_data()
