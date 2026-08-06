import psycopg

from src.config import (
    POSTGRES_DB,
    POSTGRES_HOST,
    POSTGRES_PASSWORD,
    POSTGRES_PORT,
    POSTGRES_USER,
)
from src.models import ProcessedSalesEvent


def get_connection():
    return psycopg.connect(
        host=POSTGRES_HOST,
        port=POSTGRES_PORT,
        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD,
    )


def insert_sales_event(event: ProcessedSalesEvent) -> None:
    query = """
        INSERT INTO fact_sales (
            event_id,
            event_time,
            customer_id,
            product_id,
            quantity,
            unit_price,
            total_value
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (event_id) DO NOTHING;
    """

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                query,
                (
                    event.event_id,
                    event.event_time,
                    event.customer_id,
                    event.product_id,
                    event.quantity,
                    event.unit_price,
                    event.total_value,
                ),
            )
