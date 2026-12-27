import hashlib
import json
from datetime import datetime, timezone

from sqlalchemy import select

from app.database import SessionLocal
from app.models import ExternalCustomer, DeadLetterRecord


def calculate_hash(record):
    normalized = json.dumps(
        {
            "name": record["name"],
            "email": record["email"],
            "company": record.get("company")
        },
        sort_keys=True,
        separators=(",", ":")
    )

    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def sync_customers(customers):
    inserted = 0
    updated = 0
    skipped = 0
    errors = 0

    db = SessionLocal()

    try:
        for customer in customers:
            try:
                with db.begin_nested():
                    if not isinstance(customer, dict):
                        raise ValueError("Customer record must be an object.")

                    for field in ["external_id", "name", "email"]:
                        if not customer.get(field):
                            raise ValueError(f"Missing required field: {field}")

                    external_id = customer["external_id"]
                    record_hash = calculate_hash(customer)
                    now = datetime.now(timezone.utc)

                    existing = db.execute(
                        select(ExternalCustomer).where(
                            ExternalCustomer.external_id == external_id
                        )
                    ).scalar_one_or_none()

                    if existing is None:
                        db.add(ExternalCustomer(
                            external_id=external_id,
                            name=customer["name"],
                            email=customer["email"],
                            company=customer.get("company"),
                            record_hash=record_hash,
                            created_at=now,
                            updated_at=now,
                            last_synced_at=now
                        ))
                        db.flush()
                        inserted += 1

                    elif existing.record_hash == record_hash:
                        existing.last_synced_at = now
                        skipped += 1

                    else:
                        existing.name = customer["name"]
                        existing.email = customer["email"]
                        existing.company = customer.get("company")
                        existing.record_hash = record_hash
                        existing.updated_at = now
                        existing.last_synced_at = now
                        updated += 1

            except Exception as error:
                errors += 1

                db.add(DeadLetterRecord(
                    external_id=(
                        customer.get("external_id")
                        if isinstance(customer, dict)
                        else None
                    ),
                    payload=(
                        customer
                        if isinstance(customer, dict)
                        else {"invalid_record": str(customer)}
                    ),
                    error_message=str(error),
                    status="pending",
                    retry_count=0,
                    created_at=datetime.now(timezone.utc)
                ))

        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

    return {
        "inserted": inserted,
        "updated": updated,
        "skipped": skipped,
        "errors": errors,
        "total": len(customers)
    }
