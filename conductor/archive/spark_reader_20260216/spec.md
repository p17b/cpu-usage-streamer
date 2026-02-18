# Specification: Spark Metric Reader and Parquet Writer

## Overview
Implement a Spark streaming application using PySpark to consume resource metrics from a Kafka topic and persist them into a structured Parquet-based data warehouse.

## Functional Requirements
- **Kafka Consumption:** Consume real-time metrics from the `resource_metrics` Kafka topic.
- **Spark 4.1.1 Integration:** Utilize PySpark from Spark 4.1.1 for stream processing.
- **Micro-batch Processing:** Process data in micro-batches to balance latency and throughput.
- **Schema Enforcement:** Use an explicit schema matching the Pydantic `Metric` model (hostname, ip_address, cpu_usage_percent, ram_usage_percent, timestamp).
- **Parquet Storage:** Persist the processed metrics to a local Parquet data warehouse directory (`./data/metrics_warehouse/`).
- **Execution:** Use `uvx` to run the PySpark application, ensuring a portable and isolated execution environment.

## Non-Functional Requirements
- **Data Integrity:** Ensure that only valid JSON records matching the schema are persisted.
- **Fault Tolerance:** Leverage Spark's checkpointing mechanism to ensure exactly-once or at-least-once processing semantics.
- **Efficiency:** Optimize the write process for the Parquet format to support efficient downstream analysis.

## Acceptance Criteria
- Spark application successfully connects to the Kafka broker.
- Metrics are correctly parsed according to the explicit schema.
- Data is successfully written to the target Parquet directory in micro-batches.
- The application can be started reliably using `uvx`.

## Out of Scope
- Complex data transformations or aggregations (beyond simple schema mapping).
- Multi-cloud or distributed storage integration (S3, HDFS) for this initial version.
- Real-time dashboarding or visualization.
