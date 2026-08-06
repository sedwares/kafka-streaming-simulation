from datetime import datetime, timezone
from uuid import uuid4

from src.consumer import process_event
from src.models import SalesEvent


def test_process_event_calculates_total_value():
    event = SalesEvent(
        event_id=uuid4(),
        event_time=datetime.now(timezone.utc),
        customer_id=1001,
        product_id="SKU-101",
        quantity=3,
        unit_price=10.50,
    )

    processed = process_event(event)

    assert processed.total_value == 31.50


def test_process_event_preserves_original_fields():
    event_id = uuid4()
    event_time = datetime.now(timezone.utc)

    event = SalesEvent(
        event_id=event_id,
        event_time=event_time,
        customer_id=2002,
        product_id="SKU-104",
        quantity=2,
        unit_price=25.00,
    )

    processed = process_event(event)

    assert processed.event_id == event_id
    assert processed.event_time == event_time
    assert processed.customer_id == 2002
    assert processed.product_id == "SKU-104"
    assert processed.quantity == 2
    assert processed.unit_price == 25.00
