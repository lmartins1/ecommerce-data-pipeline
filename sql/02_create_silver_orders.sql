CREATE TABLE IF NOT EXISTS silver_orders (
    silver_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    order_id INTEGER NOT NULL,
    customer_id INTEGER NOT NULL,
    product_id INTEGER NOT NULL,

    order_date DATE NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    unit_price NUMERIC(12,2) NOT NULL CHECK (unit_price >= 0),

    status VARCHAR(20) NOT NULL
        CHECK (status IN ('completed', 'cancelled')),

    source_file TEXT NOT NULL,
    ingested_at TIMESTAMPTZ NOT NULL,
    batch_id TEXT NOT NULL,

    transformed_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
);