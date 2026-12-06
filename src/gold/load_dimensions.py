from src.database.connection import get_connection


def load_customers():
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            INSERT INTO dim_customer (
                customer_id                
            )
            SELECT DISTINCT customer_id
                FROM silver_orders
            ON CONFLICT (customer_id) DO NOTHING            
        """     

        cursor.execute(sql)

        connection.commit()

        print(
            f"Registros processados para a Dimensão Cliente: "
            f"{cursor.rowcount}"
        )

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def load_products():
    connection = get_connection()
    cursor = None

    try:
        cursor = connection.cursor()

        sql = """
            INSERT INTO dim_product (
                product_id                
            )
            SELECT DISTINCT product_id
                FROM silver_orders
            ON CONFLICT (product_id) DO NOTHING            
        """       

        cursor.execute(sql)

        connection.commit()

        print(
            f"Registros processados para a Dimensão Produto: "
            f"{cursor.rowcount}"
        )

    except Exception:
        connection.rollback()
        raise

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()


def load_dates():
	connection = get_connection()
	cursor = None
	
	try: 
		cursor = connection.cursor()
		
		sql = """
			INSERT INTO dim_date (
				
				date_key,
                full_date,
                day,
                month,
                year,
                quarter
			
			)
			
			SELECT DISTINCT TO_CHAR(order_date, 'YYYYMMDD')::INTEGER, 
				order_date,
				EXTRACT(DAY FROM order_date)::INTEGER, 
				EXTRACT(MONTH FROM order_date)::INTEGER, 
				EXTRACT(YEAR FROM order_date)::INTEGER,
				EXTRACT(QUARTER FROM order_date)
                FROM silver_orders
            ON CONFLICT (full_date) DO NOTHING
			
		"""
		
		cursor.execute(sql)
		
		connection.commit()
		
		print(
			f"Registros processados para Dimensão Data: "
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
    load_customers()
    load_products()
    load_dates()