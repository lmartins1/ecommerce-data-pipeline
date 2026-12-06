from src.database.connection import get_connection

def load_fact_orders():
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            INSERT INTO fact_orders (
                order_id,
                customer_key,
                product_key,
                date_key,
                quantity,
                unit_price,
                total_amount,
                status
            )

            SELECT 
                T1.order_id, 
                T2.customer_key, 
                T3.product_key, 
                T4.date_key, 
                T1.quantity, 
                T1.unit_price, 
                (T1.quantity * T1.unit_price) AS total_amount, 
                T1.status   
            from silver_orders T1 
	            INNER JOIN dim_customer T2 
                    ON (T1.customer_id = T2.customer_id)
	            INNER JOIN dim_product T3 
                    ON (T1.product_id = T3.product_id)
	            INNER JOIN dim_date T4 
                    ON (T1.order_date = T4.full_date)
                ON CONFLICT (order_id) DO NOTHING         
        """

        cursor.execute(sql)

        connection.commit()

        print(
            f"Registros processados para a Fact Orders: "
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
    load_fact_orders()