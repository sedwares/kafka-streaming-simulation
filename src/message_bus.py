"""
Very simple in-memory message bus to simulate a Kafka topic.
"""

import queue


class MessageBus:
    def __init__(self):
        self._queue = queue.Queue()

    def publish(self, message):
        self._queue.put(message)

    def consume(self, block=True, timeout=None):
        try:
            return self._queue.get(block=block, timeout=timeout)
        except queue.Empty:
            return None


# Global singleton for a simple demo
BUS = MessageBus()
