import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from spark_reader.schema import METRIC_SCHEMA
from spark_reader.consumer import get_kafka_stream
from spark_reader.writer import write_parquet_stream

def main():
    """
    Orchestrates the Spark streaming process from Kafka to Parquet.
    """
    # Configuration from environment variables
    bootstrap_servers = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")
    topic = os.getenv("KAFKA_TOPIC", "resource_metrics")
    output_path = os.getenv("PARQUET_OUTPUT_PATH", "./data/metrics_warehouse/")
    checkpoint_path = os.getenv("SPARK_CHECKPOINT_PATH", "./data/checkpoints/")
    
    # Initialize Spark Session
    spark = (
        SparkSession.builder
        .appName("ResourceMetricSparkReader")
        .getOrCreate()
    )
    
    # Get Kafka Stream
    raw_df = get_kafka_stream(spark, bootstrap_servers, topic)
    
    # Parse JSON and enforce schema
    # Kafka source provides data in 'value' column as binary
    parsed_df = (
        raw_df.selectExpr("CAST(value AS STRING)")
        .select(from_json(col("value"), METRIC_SCHEMA).alias("data"))
        .select("data.*")
    )
    
    # Write to Parquet
    query = write_parquet_stream(parsed_df, output_path, checkpoint_path)
    
    print(f"Streaming metrics from {topic} to {output_path}...")
    query.awaitTermination()

if __name__ == "__main__":
    main()
