# Implementation Plan: Spark Metric Reader and Parquet Writer

## Phase 1: Environment and Core Logic [checkpoint: de43e3d]
- [x] Task: Set up Spark dependencies and project structure [2886ad6]
    - [x] Update `pyproject.toml` with `pyspark` and `pydantic`
    - [x] Create `src/spark_reader/` directory
- [x] Task: Implement Spark Schema and Data Model [353badd]
    - [x] Write unit tests for the Spark schema mapping
    - [x] Define the Spark schema based on the `Metric` Pydantic model in `src/spark_reader/schema.py`
- [x] Task: Conductor - User Manual Verification 'Phase 1: Environment and Core Logic' (Protocol in workflow.md)

## Phase 2: Kafka Streaming Implementation [checkpoint: babf5fa]
- [x] Task: Implement Spark Kafka Consumer [21212be]
    - [x] Write unit tests for the Kafka stream configuration (mocking Spark session)
    - [x] Implement the Kafka read logic in `src/spark_reader/consumer.py`
- [x] Task: Implement Parquet Writer Logic [129cb2e]
    - [x] Write unit tests for the Parquet write configuration
    - [x] Implement the Parquet write logic with checkpointing in `src/spark_reader/writer.py`
- [x] Task: Conductor - User Manual Verification 'Phase 2: Kafka Streaming Implementation' (Protocol in workflow.md)

## Phase 3: Integration and Execution
- [x] Task: Implement Main Entry Point [4fcd96e]
    - [ ] Write integration tests for the full streaming pipeline (if feasible with local Spark)
    - [x] Create `src/spark_reader/main.py` to orchestrate the read and write process
- [x] Task: Create Execution Script [ce58e6f]
    - [x] Develop a shell script or `uv` command to run the application using `uvx pyspark` with the necessary Kafka connector packages
- [ ] Task: Conductor - User Manual Verification 'Phase 3: Integration and Execution' (Protocol in workflow.md)
