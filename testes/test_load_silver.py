
from unittest.mock import patch

import pandas as pd
import pytest


from src.transformations.load_silver import load_silver_orders


def create_silver_df():
    return pd.DataFrame({
        "bronze_id": [1, 2],
        "order_id": [1001, 1002],
        "customer_id": [501, 502],
        "product_id": [101, 103],
        "order_date": ["2026-11-01", "2026-11-02"],
        "quantity": [2, 1],
        "unit_price": [75.50, 230.00],
        "status": ["completed", "completed"],
        "source_file": ["orders.csv", "orders.csv"],
        "ingested_at": [
            "2026-12-02 17:18:07+00",
            "2026-12-02 17:18:07+00",
        ],
        "batch_id": ["batch-test", "batch-test"],
    })


def test_load_silver_orders_success():
    df = create_silver_df()

    with patch(
        "src.transformations.load_silver.get_connection"
    ) as mock_get_connection:

        connection = mock_get_connection.return_value
        cursor = connection.cursor.return_value

        load_silver_orders(df)

        mock_get_connection.assert_called_once()

        connection.cursor.assert_called_once()

        cursor.executemany.assert_called_once()

        sql, records = cursor.executemany.call_args.args

        assert "INSERT INTO silver_orders" in sql
        assert "ON CONFLICT (bronze_id) DO NOTHING" in sql
        assert len(records) == 2

        connection.commit.assert_called_once()

        cursor.close.assert_called_once()
        connection.close.assert_called_once()

def test_load_silver_orders_rollback_on_error():
    df = create_silver_df()

    with patch(
        "src.transformations.load_silver.get_connection"
    ) as mock_get_connection:

        connection = mock_get_connection.return_value
        cursor = connection.cursor.return_value

        cursor.executemany.side_effect = RuntimeError(
            "Falha simulada na inserção"
        )

        with pytest.raises(RuntimeError):
            load_silver_orders(df)

        connection.rollback.assert_called_once()

        connection.commit.assert_not_called()

        cursor.close.assert_called_once()
        connection.close.assert_called_once()
