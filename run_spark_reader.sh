#!/bin/bash

# Configuration
# Using the same version as Spark (4.1.1) for the Kafka connector
SPARK_VERSION="4.1.1"
SPARK_KAFKA_PACKAGE="org.apache.spark:spark-sql-kafka-0-10_2.13:$SPARK_VERSION"

echo "Starting Spark Metric Reader using uvx..."

# Set PYTHONPATH to include the src directory so modules can be found
export PYTHONPATH=$PYTHONPATH:$(pwd)/src

# Run spark-submit with Kafka connector
uvx --from pyspark spark-submit \
    --packages "$SPARK_KAFKA_PACKAGE" \
    src/spark_reader/main.py
