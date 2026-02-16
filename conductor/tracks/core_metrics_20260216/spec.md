# Specification: Core Resource Metric Collection and Kafka Streaming Agent

## Goal
Implement a Python-based agent that collects CPU and RAM metrics and streams them to a Kafka topic in real-time.

## Functional Requirements
- Initialize project environment using `uv`.
- Define a Pydantic model for metrics including:
    - `hostname` (string)
    - `ip_address` (string)
    - `cpu_usage_percent` (float)
    - `ram_usage_percent` (float)
    - `timestamp` (ISO 8601 string)
- Implement a collector using `psutil`.
- Implement a Kafka producer using `confluent-kafka`.
- Provide configuration via environment variables or a configuration file for:
    - Kafka broker(s)
    - Kafka topic
    - Polling interval (seconds)

## Non-Functional Requirements
- Minimal CPU and RAM overhead.
- Resilient Kafka connection handling (basic retries).
- Google Style docstrings.
- >80% code coverage.
