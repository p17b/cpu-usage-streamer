# Implementation Plan: Core Resource Metric Collection and Kafka Streaming Agent

## Phase 1: Project Scaffolding
- [ ] Task: Initialize project with `uv`
    - [ ] Run `uv init`
    - [ ] Add dependencies: `psutil`, `confluent-kafka`, `pydantic`
    - [ ] Add dev dependencies: `pytest`, `pytest-cov`, `ruff`
- [ ] Task: Conductor - User Manual Verification 'Phase 1: Project Scaffolding' (Protocol in workflow.md)

## Phase 2: Data Modeling and Metric Collection
- [ ] Task: Implement Pydantic Metric Model
    - [ ] Write tests for the metric model validation
    - [ ] Implement the `Metric` model in `src/models.py`
- [ ] Task: Implement Metric Collector
    - [ ] Write tests for gathering CPU and RAM metrics (mocking `psutil`)
    - [ ] Implement `MetricCollector` in `src/collector.py`
- [ ] Task: Conductor - User Manual Verification 'Phase 2: Data Modeling and Metric Collection' (Protocol in workflow.md)

## Phase 3: Kafka Integration and Main Loop
- [ ] Task: Implement Kafka Producer Wrapper
    - [ ] Write tests for sending messages (mocking `confluent-kafka`)
    - [ ] Implement `KafkaStreamer` in `src/streamer.py`
- [ ] Task: Implement Main Application Loop
    - [ ] Write integration tests for the main loop
    - [ ] Implement the main entry point in `src/main.py` incorporating polling and error handling
- [ ] Task: Conductor - User Manual Verification 'Phase 3: Kafka Integration and Main Loop' (Protocol in workflow.md)
