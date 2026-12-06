
import pandas as pd
import pytest

from src.ingestion.validate_orders import (
    validate_columns,
    validate_nulls,
    validate_duplicates,
    validate_business_rules,
)


def create_valid_orders_df():
    return pd.DataFrame({
        "order_id": [1001, 1002, 1003],
        "customer_id": [501, 502, 503],
        "product_id": [101, 102, 103],
        "order_date": [
            "2026-11-01",
            "2026-11-02",
            "2026-11-03",
        ],
        "quantity": [2, 1, 3],
        "unit_price": [75.50, 230.00, 45.90],
        "status": [
            "completed",
            "completed",
            "cancelled",
        ],
    })


def test_validate_columns_with_valid_dataframe():
    df = create_valid_orders_df()

    validate_columns(df)


def test_validate_columns_with_missing_column():
    df = create_valid_orders_df()
    df = df.drop(columns=["customer_id"])

    with pytest.raises(ValueError):
        validate_columns(df)


def test_validate_nulls_with_valid_dataframe():
    df = create_valid_orders_df()

    validate_nulls(df)


def test_validate_nulls_with_null_value():
    df = create_valid_orders_df()
    df.loc[0, "customer_id"] = None

    with pytest.raises(ValueError):
        validate_nulls(df)


def test_validate_duplicates_with_valid_dataframe():
    df = create_valid_orders_df()

    validate_duplicates(df)


def test_validate_duplicates_with_duplicate_order_id():
    df = create_valid_orders_df()
    df.loc[1, "order_id"] = 1001

    with pytest.raises(ValueError):
        validate_duplicates(df)


def test_validate_business_rules_with_valid_dataframe():
    df = create_valid_orders_df()

    validate_business_rules(df)


@pytest.mark.parametrize(
    "column,value",
    [
        ("quantity", 0),
        ("quantity", -1),
        ("unit_price", -10),
        ("status", "pending"),
    ],
)
def test_validate_business_rules_with_invalid_data(
    column,
    value,
):
    df = create_valid_orders_df()
    df.loc[0, column] = value

    with pytest.raises(ValueError):
        validate_business_rules(df)


def test_validate_business_rules_accumulates_errors():
    df = create_valid_orders_df()

    df.loc[0, "quantity"] = 0
    df.loc[1, "unit_price"] = -10
    df.loc[2, "status"] = "pending"

    with pytest.raises(ValueError) as exc_info:
        validate_business_rules(df)

    error_message = str(exc_info.value)

    assert "Quantidade inválida" in error_message
    assert "Preço negativo" in error_message
    assert "Status inválido" in error_message
