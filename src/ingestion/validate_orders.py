# Colunas esperadas no arquivo de pedidos
EXPECTED_COLUMNS = [
    "order_id",
    "customer_id",
    "product_id",
    "order_date",
    "quantity",
    "unit_price",
    "status"
]

def validate_columns(df):

    missing_columns = [
        column
        for column in EXPECTED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Colunas obrigatórias ausentes: {missing_columns}"
        )

    print("Validação estrutural concluída!")

def validate_nulls(df):

    required_columns = [
        "order_id",
        "customer_id",
        "product_id",
        "order_date",
        "quantity",
        "unit_price",
        "status"
    ]

    null_counts = df[required_columns].isnull().sum()

    columns_with_nulls = null_counts[null_counts > 0]

    if not columns_with_nulls.empty:
        raise ValueError(
            f"Valores nulos encontrados: {columns_with_nulls.to_dict()}"
        )

    print("Validação de valores nulos concluída!")

def validate_duplicates(df):

    duplicated_orders = df[
        df["order_id"].duplicated(keep=False)
    ]

    if not duplicated_orders.empty:
        duplicated_ids = (
            duplicated_orders["order_id"].unique().tolist()
        )

        raise ValueError(
            f"order_id duplicados encontrados: {duplicated_ids}"
        )

    print("Validação de duplicidade concluída!")

def validate_business_rules(df):

    errors = []

    # Validação de quantidade
    invalid_quantity = df[df["quantity"] <= 0]

    if not invalid_quantity.empty:
        errors.append(
            "Quantidade inválida nos pedidos: "
            f"{invalid_quantity['order_id'].tolist()}"
        )

    # Validação de preço
    invalid_price = df[df["unit_price"] < 0]

    if not invalid_price.empty:
        errors.append(
            "Preço negativo nos pedidos: "
            f"{invalid_price['order_id'].tolist()}"
        )

    # Validação de status
    valid_status = ["completed", "cancelled"]

    invalid_status = df[
        ~df["status"].isin(valid_status)
    ]

    if not invalid_status.empty:
        errors.append(
            "Status inválido nos pedidos: "
            f"{invalid_status['order_id'].tolist()}"
        )

    # Resultado das validações
    if errors:
        raise ValueError(
            "\n".join(errors)
        )

    print("Validação das regras de negócio concluída!")