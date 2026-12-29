
import sys
import json
from pathlib import Path
from datetime import datetime, timezone

# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[3]
CLIENT_DIR = PROJECT_ROOT / "day1" / "Task3_ServiceNow_Zendesk"
DATA_DIR = PROJECT_ROOT / "day3" / "Task3_Real_Integration" / "data"
LEDGER_FILE = DATA_DIR / "sync_ledger.json"

sys.path.insert(0, str(CLIENT_DIR))

from zendesk_client import ZendeskClient


class ZendeskIntegration:

    def __init__(self):
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.client = ZendeskClient()
        self.ledger = self._load_ledger()

    def _load_ledger(self):
        if LEDGER_FILE.exists():
            return json.loads(
                LEDGER_FILE.read_text(encoding="utf-8")
            )
        return {}

    def _save_ledger(self):
        LEDGER_FILE.write_text(
            json.dumps(self.ledger, indent=4),
            encoding="utf-8"
        )

    def read_ticket(self, ticket_id):
        ticket = self.client.get_ticket(ticket_id)

        return {
            "id": ticket.get("id"),
            "subject": ticket.get("subject"),
            "status": ticket.get("status"),
            "priority": ticket.get("priority")
        }

    def create_ticket(
        self,
        title,
        description,
        reference_id,
        approved=False
    ):
        if not approved:
            return {
                "status": "approval_required",
                "message": "Approval is required before creating a real Zendesk ticket."
            }

        if not reference_id:
            return {
                "status": "error",
                "message": "A reference ID is required."
            }

        reference_id = str(reference_id)

        # Prevent duplicate creation through this integration.
        if reference_id in self.ledger:
            existing = self.ledger[reference_id]

            return {
                "status": "already_synced",
                "ticket_id": existing["ticket_id"],
                "reference_id": reference_id
            }

        # Existing Zendesk client handles OAuth, 401 refresh,
        # HTTP 429 rate limits and retryable server errors.
        ticket = self.client.create_ticket(
            title=title,
            description=description,
            reference_id=reference_id
        )

        record = {
            "ticket_id": ticket["id"],
            "reference_id": reference_id,
            "subject": ticket.get("subject", title),
            "created_at": datetime.now(timezone.utc).isoformat()
        }

        self.ledger[reference_id] = record
        self._save_ledger()

        return {
            "status": "created",
            "ticket_id": ticket["id"],
            "reference_id": reference_id
        }

    def add_comment(self, ticket_id, comment, approved=False):
        if not approved:
            return {
                "status": "approval_required",
                "message": "Approval is required before adding a real comment."
            }

        ticket = self.client.add_comment(ticket_id, comment)

        return {
            "status": "comment_added",
            "ticket_id": ticket.get("id"),
            "subject": ticket.get("subject")
        }


if __name__ == "__main__":
    integration = ZendeskIntegration()

    print("===== ZENDESK INTEGRATION TEST =====")

    print("\nAuthentication test:")
    token = integration.client._get_access_token()
    print("OAuth token obtained:", bool(token))

    print("\nTicket creation approval test:")
    result = integration.create_ticket(
        title="Day 3 Integration Approval Test",
        description="Testing approval protection for Zendesk ticket creation.",
        reference_id="DAY3-APPROVAL-TEST"
    )
    print(result)

    print("\n===== TEST COMPLETED =====")
