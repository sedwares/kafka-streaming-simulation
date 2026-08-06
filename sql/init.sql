CREATE TABLE IF NOT EXISTS fact_sales (
    event_id UUID PRIMARY KEY,
    event_time TIMESTAMPTZ NOT NULL,
    customer_id INTEGER NOT NULL,
    product_id VARCHAR(100) NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(10,2) NOT NULL CHECK (unit_price >= 0),
    total_value NUMERIC(12,2) NOT NULL CHECK (total_value >= 0),
    processed_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_fact_sales_event_time
    ON fact_sales(event_time);

CREATE INDEX IF NOT EXISTS idx_fact_sales_product_id
    ON fact_sales(product_id);
