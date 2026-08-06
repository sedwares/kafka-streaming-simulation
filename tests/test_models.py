from datetime import datetime, timezone
from uuid import uuid4

import pytest
from pydantic import ValidationError

from src.models import SalesEvent


def test_valid_sales_event():
    event = SalesEvent(
        event_id=uuid4(),
        event_time=datetime.now(timezone.utc),
        customer_id=1001,
        product_id="SKU-101",
        quantity=2,
        unit_price=19.99,
    )

    assert event.customer_id == 1001
    assert event.product_id == "SKU-101"
    assert event.quantity == 2
    assert event.unit_price == 19.99


def test_quantity_must_be_positive():
    with pytest.raises(ValidationError):
        SalesEvent(
            event_id=uuid4(),
            event_time=datetime.now(timezone.utc),
            customer_id=1001,
            product_id="SKU-101",
            quantity=0,
            unit_price=19.99,
        )


def test_customer_id_must_be_positive():
    with pytest.raises(ValidationError):
        SalesEvent(
            event_id=uuid4(),
            event_time=datetime.now(timezone.utc),
            customer_id=0,
            product_id="SKU-101",
            quantity=1,
            unit_price=19.99,
        )


def test_unit_price_cannot_be_negative():
    with pytest.raises(ValidationError):
        SalesEvent(
            event_id=uuid4(),
            event_time=datetime.now(timezone.utc),
            customer_id=1001,
            product_id="SKU-101",
            quantity=1,
            unit_price=-1.00,
        )


def test_product_id_cannot_be_empty():
    with pytest.raises(ValidationError):
        SalesEvent(
            event_id=uuid4(),
            event_time=datetime.now(timezone.utc),
            customer_id=1001,
            product_id="",
            quantity=1,
            unit_price=19.99,
        )
