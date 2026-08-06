from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class SalesEvent(BaseModel):
    event_id: UUID
    event_time: datetime
    customer_id: int = Field(gt=0)
    product_id: str = Field(min_length=1)
    quantity: int = Field(gt=0)
    unit_price: float = Field(ge=0)


class ProcessedSalesEvent(SalesEvent):
    total_value: float
