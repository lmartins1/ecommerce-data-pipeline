CREATE TABLE IF NOT EXISTS bronze_orders (

    bronze_id BIGINT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,

    order_id TEXT,
    customer_id TEXT,
    product_id TEXT,
    order_date TEXT,
    quantity TEXT,
    unit_price TEXT,
    status TEXT,

    source_file TEXT NOT NULL,

    ingested_at TIMESTAMPTZ NOT NULL
        DEFAULT CURRENT_TIMESTAMP,

    batch_id TEXT NOT NULL

);