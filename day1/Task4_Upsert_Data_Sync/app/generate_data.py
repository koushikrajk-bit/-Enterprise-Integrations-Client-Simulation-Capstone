import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
OUTPUT_FILE = BASE_DIR / "data" / "customers.json"


def generate_customers(count=50):
    customers = []

    for number in range(1, count + 1):
        customers.append({
            "external_id": f"EXT-{number:03d}",
            "name": f"Customer {number:03d}",
            "email": f"customer{number:03d}@example.com",
            "company": f"Company {number:03d}"
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(customers, file, indent=4)

    print(f"Generated {len(customers)} customer records.")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    generate_customers()
