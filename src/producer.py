import time
import random
from datetime import datetime
from message_bus import BUS


PRODUCTS = ["Widget A", "Widget B", "Widget C"]


def generate_event():
    return {
        "event_time": datetime.utcnow().isoformat(),
        "product": random.choice(PRODUCTS),
        "quantity": random.randint(1, 5),
        "price": round(random.uniform(5.0, 20.0), 2),
    }


def main():
    print("Producer started. Press Ctrl+C to stop.")
    try:
        while True:
            event = generate_event()
            BUS.publish(event)
            print(f"[PRODUCER] Sent event: {event}")
            time.sleep(1.0)
    except KeyboardInterrupt:
        print("\nProducer stopped.")


if __name__ == "__main__":
    main()
