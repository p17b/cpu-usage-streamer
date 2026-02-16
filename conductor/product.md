# Initial Concept
I want to build application that read useage of CPU and RAM and stream this to kafka topic

## Vision
The Resource Metric Streamer is a lightweight, high-performance agent designed to provide real-time visibility into system resource utilization. By capturing and streaming CPU and RAM metrics directly to Kafka, it enables a scalable architecture for monitoring, alerting, and automated infrastructure management.

## Target Users
- **System Administrators:** Who need a reliable tool for real-time monitoring of infrastructure health and performance across various environments.
- **DevOps Engineers:** Who require a steady stream of resource data to feed into automated scaling systems, alerting pipelines, and performance dashboards.

## Core Features
- **Real-time Metrics Capture:** High-frequency collection of CPU and RAM usage statistics.
- **Kafka Integration:** Seamless streaming of collected metrics to a specified Kafka topic.
- **Rich Metadata:** Every metric is enriched with essential context, including:
    - Hostname
    - IP Address
    - Precise Timestamp
- **Configurable Polling:** Ability to define the frequency of metric collection and transmission.
- **Lightweight Footprint:** Optimized to ensure minimal impact on the host system's resources while performing monitoring tasks.

## Success Criteria
- Successful delivery of accurate CPU and RAM metrics to the target Kafka topic.
- Consistent performance under varying system loads.
- Ease of deployment and configuration for different system environments.
