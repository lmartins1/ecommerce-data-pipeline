def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError(
            f"Quantidade inválida: {quantity}. "
            "A quantidade deve ser maior que zero."
        )

    return True

def validate_price(unit_price):
    if unit_price < 0:
        raise ValueError(
            f"Preço inválido: {unit_price}. "
            "O preço não pode ser negativo."
        )

    return True


def validate_status(status):
    allowed_statuses = ["completed", "cancelled"]

    if status not in allowed_statuses:
        raise ValueError(
            f"Status inválido: {status}."
        )

    return True


def validate_required_id(identifier, field_name):
    if identifier is None:
        raise ValueError(
            f"O campo {field_name} é obrigatório."
        )

    return True