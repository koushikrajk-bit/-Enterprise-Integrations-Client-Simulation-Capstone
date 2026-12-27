from app.upsert_service import calculate_hash, sync_customers


def test_hash_is_consistent():
    customer = {
        "external_id": "TEST-001",
        "name": "Test Customer",
        "email": "test@example.com",
        "company": "Test Company"
    }

    assert calculate_hash(customer) == calculate_hash(customer)


def test_hash_changes_when_data_changes():
    customer1 = {
        "external_id": "TEST-002",
        "name": "Test Customer",
        "email": "test@example.com",
        "company": "Company A"
    }

    customer2 = {
        "external_id": "TEST-002",
        "name": "Test Customer",
        "email": "test@example.com",
        "company": "Company B"
    }

    assert calculate_hash(customer1) != calculate_hash(customer2)


def test_sync_returns_expected_structure():
    customer = {
        "external_id": "TEST-003",
        "name": "Test Customer",
        "email": "test003@example.com",
        "company": "Test Company"
    }

    result = sync_customers([customer])

    assert result["total"] == 1
    assert result["inserted"] + result["updated"] + result["skipped"] == 1
    assert result["errors"] == 0
