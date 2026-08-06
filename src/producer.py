import json
import random
import time
from datetime import datetime, timezone
from uuid import uuid4

import logging
from src.logging_config import configure_logging

from confluent_kafka import Producer

from src.config import KAFKA_BOOTSTRAP_SERVERS, KAFKA_TOPIC
from src.models import SalesEvent

logger = logging.getLogger(__name__)

PRODUCTS = [
    "SKU-101",
    "SKU-102",
    "SKU-103",
    "SKU-104",
]


def generate_event() -> SalesEvent:
    return SalesEvent(
        event_id=uuid4(),
        event_time=datetime.now(timezone.utc),
        customer_id=random.randint(1000, 9999),
        product_id=random.choice(PRODUCTS),
        quantity=random.randint(1, 5),
        unit_price=round(random.uniform(5.0, 100.0), 2),
    )


def delivery_report(err, msg):
    if err is not None:
        logger.error("Message delivery failed: %s", err)
    else:
        logger.info(
            "Delivered message topic=%s partition=%s offset=%s",
            msg.topic(),
            msg.partition(),
            msg.offset(),
        )


def main():
    configure_logging()
    producer = Producer(
        {
            "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS,
        }
    )

    print(
        f"Producer started. Publishing to '{KAFKA_TOPIC}' "
        f"through {KAFKA_BOOTSTRAP_SERVERS}."
    )
    print("Press Ctrl+C to stop.")

    try:
        while True:
            event = generate_event()

            producer.produce(
                topic=KAFKA_TOPIC,
                key=str(event.event_id),
                value=json.dumps(
                    event.model_dump(),
                    default=str,
                ),
                callback=delivery_report,
            )

            producer.poll(0)

            logger.info("Produced event: %s", event.model_dump_json())

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopping producer...")

    finally:
        producer.flush()
        print("Producer stopped.")


if __name__ == "__main__":
    main()
