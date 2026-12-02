
import pandas as pd
from pathlib import Path
from src.ingestion.validate_orders import validate_columns, validate_nulls, validate_duplicates, validate_business_rules


# Localização do projeto
BASE_DIR = Path(__file__).resolve().parents[2]

# Caminho do arquivo CSV
CSV_PATH = BASE_DIR / "data" / "raw" / "orders.csv"


def extract_orders():

    print("Iniciando extração de pedidos...")

    # Verifica se o arquivo existe
    if not CSV_PATH.exists():
        raise FileNotFoundError(
            f"Arquivo não encontrado: {CSV_PATH}"
        )

    # Leitura do CSV
    df = pd.read_csv(
        CSV_PATH,
        parse_dates=["order_date"]
    )

    validate_columns(df)

    validate_nulls(df)

    validate_duplicates(df)

    validate_business_rules(df)

    print("\nExtração concluída!")

    # Quantidade de registros
    print(f"\nTotal de registros: {len(df)}")

    # Tipos das colunas
    print("\nTipos de dados:")
    print(df.dtypes)

    # Verificação de valores nulos
    print("\nValores nulos:")
    print(df.isnull().sum())

    # Verificação de duplicidades
    print(
        f"\nRegistros duplicados: {df.duplicated().sum()}"
    )

    # Visualização dos registros
    print("\nPrimeiros registros:")
    print(df.head())

    return df


if __name__ == "__main__":
    extract_orders()
