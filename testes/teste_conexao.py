
from src.database.connection import get_connection


def main():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            version(),
            current_database(),
            current_user;
    """)

    result = cursor.fetchone()

    print("Conexão realizada com sucesso!")
    print("Resultado:", result)

    cursor.close()
    connection.close()


if __name__ == "__main__":
    main()
