# Tech Stack: Resource Metric Streamer

## Core Language & Runtime
- **Language:** Python 3.9+
- **Rationale:** Python provides a great balance between development speed and system-level access. With the right libraries, it can perform metric collection and streaming very efficiently.

## Primary Libraries
- **System Metrics (`psutil`):** Used for gathering real-time CPU and RAM utilization statistics. It is cross-platform and highly reliable.
- **Kafka Integration (`confluent-kafka`):** A high-performance Python client for Apache Kafka, built on the C-based `librdkafka` library, ensuring low-latency data transmission.

## Data Format
- **Serialization:** JSON
- **Rationale:** JSON is lightweight, human-readable, and universally supported by Kafka consumers and processing engines (e.g., Spark, Flink).

## Infrastructure & Deployment
- **Kafka Broker:** A reachable Kafka cluster (can be local, self-hosted, or managed).
- **Environment:** The agent is designed to run on Linux-based systems (optimized for the target monitoring environment).
