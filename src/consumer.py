import time
from message_bus import BUS


def process_event(event):
    total_value = event["quantity"] * event["price"]
    event["total_value"] = round(total_value, 2)
    return event


def main():
    print("Consumer started. Waiting for events... Press Ctrl+C to stop.")
    try:
        while True:
            event = BUS.consume(timeout=1.0)
            if event is None:
                continue
            processed = process_event(event)
            print(f"[CONSUMER] Received event: {processed}")
            # Here you could insert into a DB or write to a file
            time.sleep(0.2)
    except KeyboardInterrupt:
        print("\nConsumer stopped.")


if __name__ == "__main__":
    main()
