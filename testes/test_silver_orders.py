import pytest

from src.transformations.quality_checks import validate_quantity,validate_price,validate_status,validate_required_id

@pytest.mark.parametrize(
    "quantity",
    [1, 2, 5, 10, 100]
)
def test_valid_quantity(quantity):
    assert validate_quantity(quantity) is True


@pytest.mark.parametrize(
    "quantity",
    [0, -1, -5]
)

def test_invalid_quantity(quantity):
    with pytest.raises(ValueError):
        validate_quantity(quantity)

@pytest.mark.parametrize(
    "unit_price",
    [0, 10.50, 100, 999.99]
)
def test_valid_price(unit_price):
    assert validate_price(unit_price) is True


@pytest.mark.parametrize(
    "unit_price",
    [-1, -10.50, -100]
)
def test_invalid_price(unit_price):
    with pytest.raises(ValueError):
        validate_price(unit_price)


@pytest.mark.parametrize(
    "status",
    ["completed", "cancelled"]
)
def test_valid_status(status):
    assert validate_status(status) is True


@pytest.mark.parametrize(
    "status",
    ["pending", "processing", "invalid"]
)
def test_invalid_status(status):
    with pytest.raises(ValueError):
        validate_status(status)


@pytest.mark.parametrize(
    "identifier",
    [501, 101, 1001]
)
def test_valid_required_id(identifier):
    assert validate_required_id(identifier, "customer_id") is True


def test_invalid_required_id():
    with pytest.raises(ValueError):
        validate_required_id(None, "customer_id")

