import uuid #permite gerar identificadores únicos
#from pathlib import Path #permite trabalhar com caminhos de arquivos.
from src.database.connection import get_connection


def generate_batch_id():

    return str(uuid.uuid4())

def prepare_orders(df):
    records = df.astype(str).to_records(index=False).tolist()
    return records

def insert_orders(records, batch_id, source_file):
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            INSERT INTO bronze_orders(
                order_id, 
                customer_id,
                product_id,
                order_date,
                quantity,
                unit_price,
                status, 
                source_file,
                batch_id
            ) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        data = [
            (*record, source_file, batch_id)
            for record in records
        ]

        cursor.executemany(sql, data)

        connection.commit()

        print(f"{cursor.rowcount} registros inseridos com sucesso.")

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()
        connection.close()
