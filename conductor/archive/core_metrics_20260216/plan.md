# Implementation Plan: Core Resource Metric Collection and Kafka Streaming Agent

## Phase 1: Project Scaffolding
- [x] Task: Initialize project with `uv` [190c84a]
    - [x] Run `uv init`
    - [x] Add dependencies: `psutil`, `confluent-kafka`, `pydantic`
    - [x] Add dev dependencies: `pytest`, `pytest-cov`, `ruff`
- [x] Task: Conductor - User Manual Verification 'Phase 1: Project Scaffolding' (Protocol in workflow.md) [checkpoint: 190c84a]

## Phase 2: Data Modeling and Metric Collection
- [x] Task: Implement Pydantic Metric Model [78a2e7e]
    - [x] Write tests for the metric model validation
    - [x] Implement the `Metric` model in `src/models.py`
- [x] Task: Implement Metric Collector [9972c19]
    - [x] Write tests for gathering CPU and RAM metrics (mocking `psutil`)
    - [x] Implement `MetricCollector` in `src/collector.py`
- [x] Task: Conductor - User Manual Verification 'Phase 2: Data Modeling and Metric Collection' (Protocol in workflow.md) [checkpoint: 9972c19]

## Phase 3: Kafka Integration and Main Loop
- [x] Task: Implement Kafka Producer Wrapper [81184cb]
    - [x] Write tests for sending messages (mocking `confluent-kafka`)
    - [x] Implement `KafkaStreamer` in `src/streamer.py`
- [x] Task: Implement Main Application Loop [a9d791f]
    - [x] Write integration tests for the main loop
    - [x] Implement the main entry point in `src/main.py` incorporating polling and error handling
- [x] Task: Conductor - User Manual Verification 'Phase 3: Kafka Integration and Main Loop' (Protocol in workflow.md) [checkpoint: a9d791f]
