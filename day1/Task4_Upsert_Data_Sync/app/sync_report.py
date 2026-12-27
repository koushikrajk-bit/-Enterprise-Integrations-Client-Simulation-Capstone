from app.database import SessionLocal
from app.models import ExternalCustomer, DeadLetterRecord


def generate_report():
    db = SessionLocal()

    try:
        total_customers = db.query(ExternalCustomer).count()
        total_dead_letters = db.query(DeadLetterRecord).count()

        resolved = db.query(DeadLetterRecord).filter_by(
            status="resolved"
        ).count()

        pending = db.query(DeadLetterRecord).filter_by(
            status="pending"
        ).count()

        print("\n========== DATA SYNC REPORT ==========")
        print("Total customers:", total_customers)
        print("Total dead-letter records:", total_dead_letters)
        print("Resolved records:", resolved)
        print("Pending records:", pending)
        print("======================================\n")

    finally:
        db.close()


if __name__ == "__main__":
    generate_report()
