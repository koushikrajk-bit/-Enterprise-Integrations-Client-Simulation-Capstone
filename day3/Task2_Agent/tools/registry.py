
import json
from pathlib import Path

from answer import generate_answer

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

TICKETS_FILE = DATA_DIR / "tickets.json"


def search_knowledge(question):
    result = generate_answer(question)

    return {
        "answer": result["answer"],
        "sources": result["sources"]
    }


def check_refund_policy(question):
    return search_knowledge(
        "What is the refund policy? " + question
    )


def create_support_ticket(customer, issue):
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    tickets = []

    if TICKETS_FILE.exists():
        tickets = json.loads(
            TICKETS_FILE.read_text(encoding="utf-8")
        )

    ticket = {
        "ticket_id": len(tickets) + 1,
        "customer": customer,
        "issue": issue,
        "status": "Open"
    }

    tickets.append(ticket)

    TICKETS_FILE.write_text(
        json.dumps(tickets, indent=4),
        encoding="utf-8"
    )

    return {
        "message": "Support ticket created.",
        "ticket": ticket
    }


def send_customer_message(customer, message):
    # Simulation only. No real message is sent.
    return {
        "message": "Approved customer message action executed (simulation).",
        "customer": customer,
        "content": message
    }


def delete_customer_record(customer_id):
    # Simulation only. No external customer record is deleted.
    return {
        "message": "Approved deletion action executed (simulation).",
        "customer_id": customer_id
    }


TOOL_REGISTRY = {
    "search_knowledge": {
        "function": search_knowledge,
        "risk": "READ"
    },
    "check_refund_policy": {
        "function": check_refund_policy,
        "risk": "READ"
    },
    "create_support_ticket": {
        "function": create_support_ticket,
        "risk": "WRITE"
    },
    "send_customer_message": {
        "function": send_customer_message,
        "risk": "SEND"
    },
    "delete_customer_record": {
        "function": delete_customer_record,
        "risk": "DELETE"
    }
}
