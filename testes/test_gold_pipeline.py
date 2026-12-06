from unittest.mock import patch, call, Mock

from src.gold import run_gold_pipeline

def test_gold_loads():

    manager = Mock()

    with patch("src.gold.run_gold_pipeline.load_customers") as mock_customers, \
    patch("src.gold.run_gold_pipeline.load_products") as mock_products, \
    patch("src.gold.run_gold_pipeline.load_dates") as mock_dates, \
    patch("src.gold.run_gold_pipeline.load_fact_orders") as mock_fact:

        manager.attach_mock(mock_customers, "customers")
        manager.attach_mock(mock_products, "products")
        manager.attach_mock(mock_dates, "dates")
        manager.attach_mock(mock_fact, "fact")

        run_gold_pipeline.run_gold_pipeline()

    expected_calls = [
        call.customers(),
        call.products(),
        call.dates(),
        call.fact()
    ]

    assert manager.mock_calls == expected_calls