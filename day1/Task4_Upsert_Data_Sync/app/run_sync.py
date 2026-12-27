import json
from pathlib import Path

from app.upsert_service import sync_customers
from app.sync_report import generate_report

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_FILE = BASE_DIR / "data" / "customers.json"


def run():
    with DATA_FILE.open("r", encoding="utf-8") as file:
        customers = json.load(file)

    print(f"Loaded {len(customers)} customer records.")

    result = sync_customers(customers)

    print("\n========== SYNC RESULT ==========")
    for key, value in result.items():
        print(f"{key.capitalize()}: {value}")
    print("=================================")

    generate_report()


if __name__ == "__main__":
    run()
