from src.database.connection import get_connection
import pandas as pd


def extract_bronze_orders():
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            SELECT
                order_id,
                customer_id,
                product_id,
                order_date,
                quantity,
                unit_price,
                status,
                source_file,
                ingested_at,
                batch_id,
                bronze_id
            FROM bronze_orders
        """

        cursor.execute(sql)

        records = cursor.fetchall()

        columns = [description[0] for description in cursor.description]

        df = pd.DataFrame(records, columns=columns)

        print(f"Registros extraídos da Bronze: {len(df)}")

        return df

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


if __name__ == "__main__":
    df = extract_bronze_orders()

    print("\nPrimeiros registros:")
    print(df.head())

    print("\nColunas:")
    print(df.columns.tolist())