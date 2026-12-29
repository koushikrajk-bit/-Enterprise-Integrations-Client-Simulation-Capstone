
import sys
import json
from pathlib import Path
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parents[1]
PROJECT_DIR = BASE_DIR.parent

RAG_APP = PROJECT_DIR / "Task1_RAG" / "app"
TOOLS_DIR = BASE_DIR / "tools"

sys.path.insert(0, str(RAG_APP))
sys.path.insert(0, str(TOOLS_DIR))

from guards import validate_input, validate_output
from registry import TOOL_REGISTRY

AUDIT_DIR = BASE_DIR / "data"
AUDIT_FILE = AUDIT_DIR / "audit.jsonl"


def write_audit(tool, risk, status, details):
    AUDIT_DIR.mkdir(parents=True, exist_ok=True)

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "tool": tool,
        "risk": risk,
        "status": status,
        "details": details
    }

    with open(AUDIT_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")


def execute_tool(tool_name, arguments, approved=False):
    for value in arguments.values():
        valid, message = validate_input(str(value))

        if not valid:
            write_audit(tool_name, "UNKNOWN", "BLOCKED", message)
            return {"status": "blocked", "message": message}

    tool = TOOL_REGISTRY.get(tool_name)

    if not tool:
        write_audit(tool_name, "UNKNOWN", "BLOCKED", "Unknown tool")
        return {"status": "error", "message": "Unknown tool"}

    risk = tool["risk"]

    if risk in ["SEND", "DELETE"] and not approved:
        write_audit(
            tool_name, risk, "PENDING_APPROVAL",
            "User approval required"
        )
        return {
            "status": "approval_required",
            "risk": risk,
            "message": "Explicit approval is required before this action."
        }

    if risk == "WRITE":
        print("[NOTIFICATION] A WRITE action is being performed.")

    try:
        result = tool["function"](**arguments)

        safe_result = {
            key: validate_output(value) if isinstance(value, str) else value
            for key, value in result.items()
        }

        write_audit(tool_name, risk, "SUCCESS", "Tool executed successfully")

        return {
            "status": "success",
            "risk": risk,
            "result": safe_result
        }

    except Exception as error:
        write_audit(tool_name, risk, "FAILED", str(error))
        return {"status": "error", "message": str(error)}


if __name__ == "__main__":
    print("\n===== CUSTOMER SUPPORT AGENT =====")

    tasks = [
        ("search_knowledge", {
            "question": "How many days are allowed for a refund?"
        }),
        ("check_refund_policy", {
            "question": "How long do refunds take?"
        }),
        ("create_support_ticket", {
            "customer": "Demo Customer",
            "issue": "Refund request"
        }),
        ("send_customer_message", {
            "customer": "Demo Customer",
            "message": "Your refund request is being reviewed."
        }),
        ("delete_customer_record", {
            "customer_id": "DEMO-101"
        })
    ]

    for tool_name, arguments in tasks:
        print(f"\n{tool_name}:")
        print(execute_tool(tool_name, arguments))

    print("\n===== AGENT TASKS COMPLETED =====")
