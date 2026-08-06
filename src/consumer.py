import json

from confluent_kafka import Consumer, KafkaError, Producer
from pydantic import ValidationError

from src.config import (
    KAFKA_BOOTSTRAP_SERVERS,
    KAFKA_DLQ_TOPIC,
    KAFKA_GROUP_ID,
    KAFKA_TOPIC,
)
from src.database import insert_sales_event
from src.models import ProcessedSalesEvent, SalesEvent

import logging
from src.logging_config import configure_logging

logger = logging.getLogger(__name__)



def process_event(event: SalesEvent) -> ProcessedSalesEvent:
    total_value = round(
        event.quantity * event.unit_price,
        2,
    )

    return ProcessedSalesEvent(
        **event.model_dump(),
        total_value=total_value,
    )


def send_to_dlq(
    producer: Producer,
    original_value: bytes,
    error_message: str,
) -> None:
    payload = {
        "original_message": original_value.decode(
            "utf-8",
            errors="replace",
        ),
        "error": error_message,
    }

    producer.produce(
        topic=KAFKA_DLQ_TOPIC,
        value=json.dumps(payload),
    )

    producer.flush()


def main():
    configure_logging()
    consumer = Consumer(
        {
            "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS,
            "group.id": KAFKA_GROUP_ID,
            "auto.offset.reset": "earliest",
            "enable.auto.commit": False,
        }
    )

    dlq_producer = Producer(
        {
            "bootstrap.servers": KAFKA_BOOTSTRAP_SERVERS,
        }
    )

    consumer.subscribe([KAFKA_TOPIC])

    print(
        f"Consumer started. Listening to '{KAFKA_TOPIC}' "
        f"as group '{KAFKA_GROUP_ID}'."
    )
    print("Manual offset commits enabled.")
    print("Press Control+C to stop.")

    try:
        while True:
            message = consumer.poll(1.0)

            if message is None:
                continue

            if message.error():
                if message.error().code() == KafkaError._PARTITION_EOF:
                    continue

                print(f"[KAFKA ERROR] {message.error()}")
                continue

            try:
                payload = json.loads(
                    message.value().decode("utf-8")
                )

                event = SalesEvent.model_validate(payload)
                processed_event = process_event(event)

                insert_sales_event(processed_event)

                consumer.commit(
                    message=message,
                    asynchronous=False,
                )

                logger.info(
                    "Processed event_id=%s product=%s total_value=%s "
                    "partition=%s offset=%s status=committed",
                    processed_event.event_id,
                    processed_event.product_id,
                    processed_event.total_value,
                    message.partition(),
                    message.offset(),
                )

            except (json.JSONDecodeError, ValidationError) as exc:
                logger.warning(
                    "Invalid event offset=%s error=%s",
                    message.offset(),
                    exc,
                )

                send_to_dlq(
                    dlq_producer,
                    message.value(),
                    str(exc),
                )

                consumer.commit(
                    message=message,
                    asynchronous=False,
                )

                logger.warning(
                    "Sent event to DLQ offset=%s topic=%s",
                    message.offset(),
                    KAFKA_DLQ_TOPIC,
                )
            except Exception as exc:
                logger.error(
                    "Processing error offset=%s error=%s",
                    message.offset(),
                    exc,
                )

                logger.warning(
                    "Offset not committed; Kafka can redeliver this message."
                )

    except KeyboardInterrupt:
        print("\nStopping consumer...")

    finally:
        consumer.close()
        dlq_producer.flush()
        print("Consumer stopped.")


if __name__ == "__main__":
    main()
