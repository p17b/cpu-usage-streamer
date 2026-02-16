# Specification: Local Kafka Broker with KRaft using Podman

## Goal
Provide a simple, containerized Kafka environment for local development and testing of the Resource Metric Streamer agent.

## Functional Requirements
- Create a `docker-compose.yaml` compatible with Podman/Podman Compose.
- Use a Kafka image that supports KRaft mode (e.g., `confluentinc/cp-kafka`).
- Expose Kafka on a consistent local port (9092).
- Ensure the broker is reachable from the host machine.

## Tasks
- Implement the compose file.
- Update documentation with instructions for starting/stopping the broker.
- Verify connectivity from the agent.
