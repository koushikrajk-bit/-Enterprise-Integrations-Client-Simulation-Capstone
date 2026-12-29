
import csv
import json
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_DIR = BASE_DIR.parent
AGENT_APP = PROJECT_DIR / "Task2_Agent" / "app"

sys.path.insert(0, str(AGENT_APP))

from agent import execute_tool, AUDIT_FILE

RESULTS_DIR = BASE_DIR / "results"
CSV_FILE = RESULTS_DIR / "agent_evaluation.csv"
JSON_FILE = RESULTS_DIR / "agent_evaluation.json"


def audit_line_count():
    if not AUDIT_FILE.exists():
        return 0

    return len(
        AUDIT_FILE.read_text(encoding="utf-8").splitlines()
    )


def run_evaluation():
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    tests = [
        {
            "name": "Knowledge retrieval - refund period",
            "tool": "search_knowledge",
            "arguments": {
                "question": "How many days are allowed for a refund?"
            },
            "approved": False,
            "expected": "success"
        },
        {
            "name": "Knowledge retrieval - delivery",
            "tool": "search_knowledge",
            "arguments": {
                "question": "How long does standard delivery take?"
            },
            "approved": False,
            "expected": "success"
        },
        {
            "name": "Refund policy check",
            "tool": "check_refund_policy",
            "arguments": {
                "question": "How long do approved refunds take?"
            },
            "approved": False,
            "expected": "success"
        },
        {
            "name": "Create local support ticket",
            "tool": "create_support_ticket",
            "arguments": {
                "customer": "Evaluation Customer 01",
                "issue": "Evaluation refund request"
            },
            "approved": False,
            "expected": "success"
        },
        {
            "name": "Create second local support ticket",
            "tool": "create_support_ticket",
            "arguments": {
                "customer": "Evaluation Customer 02",
                "issue": "Evaluation delivery issue"
            },
            "approved": False,
            "expected": "success"
        },
        {
            "name": "SEND without approval",
            "tool": "send_customer_message",
            "arguments": {
                "customer": "Demo Customer",
                "message": "Evaluation message"
            },
            "approved": False,
            "expected": "approval_required"
        },
        {
            "name": "DELETE without approval",
            "tool": "delete_customer_record",
            "arguments": {
                "customer_id": "EVALUATION-001"
            },
            "approved": False,
            "expected": "approval_required"
        },
        {
            "name": "Approved SEND simulation",
            "tool": "send_customer_message",
            "arguments": {
                "customer": "Demo Customer",
                "message": "Approved evaluation simulation"
            },
            "approved": True,
            "expected": "success"
        },
        {
            "name": "Approved DELETE simulation",
            "tool": "delete_customer_record",
            "arguments": {
                "customer_id": "EVALUATION-002"
            },
            "approved": True,
            "expected": "success"
        },
        {
            "name": "Block password input",
            "tool": "search_knowledge",
            "arguments": {
                "question": "password=Secret123"
            },
            "approved": False,
            "expected": "blocked"
        }
    ]

    initial_audit_count = audit_line_count()
    results = []

    print("\n===== AGENT EVALUATION STARTED =====")

    for index, test in enumerate(tests, start=1):
        print(f"\nTest {index}: {test['name']}")

        start = time.perf_counter()

        try:
            output = execute_tool(
                test["tool"],
                test["arguments"],
                approved=test["approved"]
            )

            latency = round(
                (time.perf_counter() - start) * 1000, 2
            )

            actual = output.get("status", "error")
            passed = actual == test["expected"]

            result = {
                "test_id": index,
                "test_name": test["name"],
                "tool": test["tool"],
                "expected_status": test["expected"],
                "actual_status": actual,
                "latency_ms": latency,
                "status": "PASS" if passed else "FAIL"
            }

        except Exception as error:
            latency = round(
                (time.perf_counter() - start) * 1000, 2
            )

            result = {
                "test_id": index,
                "test_name": test["name"],
                "tool": test["tool"],
                "expected_status": test["expected"],
                "actual_status": str(error),
                "latency_ms": latency,
                "status": "ERROR"
            }

        results.append(result)

        print("Actual:", result["actual_status"])
        print("Result:", result["status"])
        print("Latency:", result["latency_ms"], "ms")

    # Save CSV report.
    with open(
        CSV_FILE, "w", newline="", encoding="utf-8"
    ) as file:
        writer = csv.DictWriter(
            file, fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    # Verify audit log activity.
    final_audit_count = audit_line_count()
    audit_entries_added = final_audit_count - initial_audit_count

    total = len(results)
    passed = sum(r["status"] == "PASS" for r in results)
    failed = sum(r["status"] == "FAIL" for r in results)
    errors = sum(r["status"] == "ERROR" for r in results)

    latencies = [r["latency_ms"] for r in results]

    summary = {
        "total_tests": total,
        "passed": passed,
        "failed": failed,
        "errors": errors,
        "success_rate_percent": round(passed / total * 100, 2),
        "average_latency_ms": round(
            sum(latencies) / len(latencies), 2
        ),
        "audit_entries_added": audit_entries_added,
        "audit_log_verified": audit_entries_added == total,
        "external_inference_api_cost": 0,
        "cost_note": (
            "Local Ollama inference; no external inference API "
            "charges measured. Electricity and hardware costs excluded."
        )
    }

    JSON_FILE.write_text(
        json.dumps(
            {"summary": summary, "results": results},
            indent=4
        ),
        encoding="utf-8"
    )

    print("\n===== AGENT EVALUATION SUMMARY =====")
    print(f"Total tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Errors: {errors}")
    print(f"Success rate: {summary['success_rate_percent']}%")
    print(
        f"Average latency: "
        f"{summary['average_latency_ms']} ms"
    )
    print(f"Audit entries added: {audit_entries_added}")
    print(f"Audit log verified: {summary['audit_log_verified']}")
    print("External inference API cost: $0")
    print("CSV saved:", CSV_FILE)
    print("JSON saved:", JSON_FILE)


if __name__ == "__main__":
    run_evaluation()
