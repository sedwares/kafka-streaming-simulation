from src.models import SalesEvent
from src.producer import generate_event


def test_generate_event_returns_sales_event():
    event = generate_event()

    assert isinstance(event, SalesEvent)


def test_generated_event_has_valid_values():
    event = generate_event()

    assert event.customer_id > 0
    assert event.product_id
    assert event.quantity > 0
    assert event.unit_price >= 0
