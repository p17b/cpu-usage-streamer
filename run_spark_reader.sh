#!/bin/bash

# Configuration
KAFKA_VERSION="3.5.0" # Connector version compatible with Spark 4.1.1 (Kafka 3.5+)
SPARK_KAFKA_PACKAGE="org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.0-preview2" # Adjusting for Spark 4.x

echo "Starting Spark Metric Reader using uvx..."

# Run pyspark with Kafka connector
# Note: uvx will handle the environment and download pyspark if needed
# We pass the --packages to spark-submit via the command line arguments
uvx --from pyspark pyspark \
    --packages org.apache.spark:spark-sql-kafka-0-10_2.13:4.0.0-preview2 \
    src/spark_reader/main.py
