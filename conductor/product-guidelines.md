# Product Guidelines: Resource Metric Streamer

## Operational Philosophy
The Resource Metric Streamer must be a "silent observer." Its primary goal is to provide high-fidelity data with minimal impact on the host system.

## Technical Standards
- **Performance & Efficiency:** The agent must be written in a language and style that minimizes its own resource footprint. Avoid heavy runtimes or excessive allocations.
- **Reliability:** The connection to Kafka should be resilient, implementing sensible retry logic and buffering to handle transient network issues without losing data.
- **Precision:** Timestamps must be captured at the moment of measurement with at least millisecond precision to ensure accurate time-series analysis.

## Data Design
- **Structured Metrics:** All metrics streamed to Kafka should follow a consistent, well-defined schema (e.g., JSON) to facilitate easy parsing by downstream consumers.
- **Contextual Enrichment:** Every message must contain the host's unique identifier (hostname/IP) to allow for multi-node aggregation.

## Documentation & Maintainability
- **Self-Documenting Configuration:** Configuration parameters should be clearly named and documented within the configuration file or environment variable definitions.
- **Log Clarity:** Internal logs should be concise but informative, following standard log levels (INFO, WARN, ERROR) to aid in troubleshooting the agent's behavior.
