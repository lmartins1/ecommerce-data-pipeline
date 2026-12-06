from src.gold.load_dimensions import load_customers, load_products, load_dates
from src.gold.load_fact_orders import load_fact_orders

def run_gold_pipeline():
    load_customers()
    load_products()
    load_dates()
    load_fact_orders()


if __name__ == "__main__":
    run_gold_pipeline()
