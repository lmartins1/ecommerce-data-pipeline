from src.database.connection import get_connection


def load_silver_orders(df):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            INSERT INTO silver_orders (
                bronze_id,
                order_id,
                customer_id,
                product_id,
                order_date,
                quantity,
                unit_price,
                status,
                source_file,
                ingested_at,
                batch_id
            )
            VALUES (
                %s, %s, %s, %s, %s, %s,
                %s, %s, %s, %s, %s
            )
            ON CONFLICT (bronze_id) DO NOTHING
        """

        columns = [
            "bronze_id",
            "order_id",
            "customer_id",
            "product_id",
            "order_date",
            "quantity",
            "unit_price",
            "status",
            "source_file",
            "ingested_at",
            "batch_id"
        ]

        records = list(
            df[columns].itertuples(index=False, name=None)
        )

        cursor.executemany(sql, records)

        connection.commit()

        print(
            f"Registros processados para a Silver: "
            f"{cursor.rowcount}"
        )

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


if __name__ == "__main__":
    from src.transformations.extract_bronze import (
        extract_bronze_orders
    )
    from src.transformations.transform_orders import (
        transform_orders
    )

    df_bronze = extract_bronze_orders()
    df_silver = transform_orders(df_bronze)

    load_silver_orders(df_silver)