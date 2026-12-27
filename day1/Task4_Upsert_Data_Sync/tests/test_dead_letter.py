from uuid import uuid4

from app.upsert_service import sync_customers
from app.dead_letter_service import get_pending_records


def test_invalid_customer_goes_to_dead_letter():
    test_id = f"TEST-FAIL-{uuid4().hex[:12]}"

    customer = {
        "external_id": test_id,
        "name": "",
        "email": "test@example.com",
        "company": "Test Company"
    }

    result = sync_customers([customer])

    assert result["errors"] == 1

    records = [
        record for record in get_pending_records()
        if record.external_id == test_id
    ]

    assert len(records) == 1
    assert records[0].status == "pending"


def test_mixed_batch_processing():
    test_suffix = uuid4().hex[:12]

    customers = [
        {
            "external_id": f"TEST-MIX-VALID-{test_suffix}",
            "name": "Valid Customer",
            "email": f"valid-{test_suffix}@example.com",
            "company": "Demo"
        },
        {
            "external_id": f"TEST-MIX-INVALID-{test_suffix}",
            "name": "",
            "email": f"invalid-{test_suffix}@example.com",
            "company": "Demo"
        }
    ]

    result = sync_customers(customers)

    assert result["inserted"] == 1
    assert result["errors"] == 1
    assert result["total"] == 2
