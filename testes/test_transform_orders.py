
import pandas as pd
from decimal import Decimal

from src.transformations.transform_orders import transform_orders


def create_orders_df():
    return pd.DataFrame({
        "order_id": ["1001"],
        "customer_id": ["501"],
        "product_id": ["101"],
        "order_date": ["2026-11-01"],
        "quantity": ["2"],
        "unit_price": ["75.50"],
        "status": ["completed"],
    })


def test_transform_orders_converts_integer_columns():
    df = create_orders_df()

    transformed_df = transform_orders(df)

    assert transformed_df["order_id"].iloc[0] == 1001
    assert transformed_df["quantity"].iloc[0] == 2


def test_transform_orders_converts_date():
    df = create_orders_df()

    transformed_df = transform_orders(df)

    assert transformed_df["order_date"].iloc[0].isoformat() == "2026-11-01"


def test_transform_orders_converts_price_to_decimal():
    df = create_orders_df()

    transformed_df = transform_orders(df)

    assert transformed_df["unit_price"].iloc[0] == Decimal("75.50")
    assert isinstance(
        transformed_df["unit_price"].iloc[0],
        Decimal
    )
