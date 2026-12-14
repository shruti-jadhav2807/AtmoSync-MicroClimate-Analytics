# Architecture
```text
Python sensor simulator
        |
        v
Kafka topic: microclimate-readings
        |
        v
Python consumer + validation + risk calculation
        |
        v
PostgreSQL 16
        |
        v
Streamlit + Plotly dashboard
```
The producer creates unique JSON events. The consumer validates required fields and numeric ranges, computes an illustrative risk indicator, and inserts records. A unique event ID constraint prevents duplicate database rows. Production improvements: dead-letter topic, structured logs, schema registry, secrets management, retry/backoff, monitoring, authentication and migrations.
