import pandas as pd
from decimal import Decimal
from src.transformations.extract_bronze import extract_bronze_orders


def transform_orders(df):

    df["order_id"] = df["order_id"].astype(int)
    df["customer_id"] = df["customer_id"].astype(int)
    df["product_id"] = df["product_id"].astype(int)

    df["order_date"] = pd.to_datetime(
        df["order_date"]
    ).dt.date #Extrai somente a data

    df["quantity"] = df["quantity"].astype(int)    

    df["unit_price"] = df["unit_price"].apply(
        lambda value: Decimal(str(value))
    )

    return df

if __name__ == "__main__":
    df_bronze = extract_bronze_orders()

    df_silver = transform_orders(df_bronze)

    print("\nDataFrame transformado:")
    print(df_silver.head())

    print("\nTipos após transformação:")
    print(df_silver.dtypes)

    print(f"\nTotal de registros: {len(df_silver)}")

    print("\nMetadados preservados:")
    print(df_silver[[
        "source_file",
        "ingested_at",
        "batch_id"
    ]].head(1))

    print("\nTipo do preço:")
    print(type(df_silver["unit_price"].iloc[0]))