from datetime import datetime, timezone

from app.database import SessionLocal
from app.models import DeadLetterRecord


def store_failed_record(customer, error_message):
    db = SessionLocal()

    try:
        record = DeadLetterRecord(
            external_id=customer.get("external_id"),
            payload=customer,
            error_message=str(error_message),
            status="pending",
            retry_count=0,
            created_at=datetime.now(timezone.utc)
        )

        db.add(record)
        db.commit()
        db.refresh(record)

        return record.id

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_pending_records():
    db = SessionLocal()

    try:
        return db.query(DeadLetterRecord).filter_by(
            status="pending"
        ).order_by(DeadLetterRecord.id).all()
    finally:
        db.close()


def get_dead_letter_count():
    db = SessionLocal()

    try:
        return db.query(DeadLetterRecord).count()
    finally:
        db.close()


def retry_pending_records():
    from app.upsert_service import sync_customers

    db = SessionLocal()
    results = {
        "resolved": 0,
        "still_pending": 0,
        "errors": 0
    }

    try:
        records = db.query(DeadLetterRecord).filter_by(
            status="pending"
        ).order_by(DeadLetterRecord.id).all()

        for record in records:
            record.retry_count += 1
            record.last_retry_at = datetime.now(timezone.utc)

            try:
                customer = record.payload

                required = ["external_id", "name", "email"]
                if not isinstance(customer, dict):
                    raise ValueError("Payload must be a customer object.")

                for field in required:
                    if not customer.get(field):
                        raise ValueError(f"Missing required field: {field}")

                result = sync_customers([customer])

                if result["errors"] == 0:
                    record.status = "resolved"
                    results["resolved"] += 1
                else:
                    results["still_pending"] += 1

            except Exception as error:
                record.error_message = str(error)
                results["still_pending"] += 1
                results["errors"] += 1

        db.commit()
        return results

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()
