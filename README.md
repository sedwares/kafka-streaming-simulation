# Real-Time Kafka Data Pipeline

A production-style streaming data pipeline built with **Python, Apache Kafka, PostgreSQL, Docker, Pydantic, and pytest**.

The project generates sales events, publishes them to Kafka, validates and transforms them through a Python consumer, and persists analytics-ready records to PostgreSQL.

It also demonstrates manual Kafka offset management, idempotent database writes, dead-letter handling, schema validation, structured logging, and automated testing.

---

## Architecture

```text
Python Producer
      |
      v
Pydantic Validation
      |
      v
Apache Kafka
sales-events topic
      |
      v
Python Consumer
      |
      +--> JSON deserialization
      +--> Schema validation
      +--> Transformation
      +--> total_value calculation
      |
      v
PostgreSQL
fact_sales
