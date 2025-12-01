# Kafka-Style Real-Time Streaming Simulation (Python)

This project simulates a Kafka-like producer/consumer streaming system using pure Python.  
It is designed to demonstrate core streaming concepts **without** requiring a real Kafka cluster.

---

## 🧩 Components

- `producer.py` – Generates events and publishes them to a simple in-memory message bus  
- `consumer.py` – Consumes events, applies transformations, and prints/aggregates them  
- `message_bus.py` – Minimal "broker" abstraction using an in-memory queue  

---

## ▶️ How to Run

In one terminal (consumer):

```bash
python src/consumer.py
