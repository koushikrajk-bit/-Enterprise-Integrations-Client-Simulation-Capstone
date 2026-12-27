
import os
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

from ticket_client import TicketClient

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)


class ZendeskClient(TicketClient):

    def __init__(self):
        self.subdomain = os.getenv("ZENDESK_SUBDOMAIN")
        self.client_id = os.getenv("ZENDESK_CLIENT_ID")
        self.client_secret = os.getenv("ZENDESK_CLIENT_SECRET")
        self.reference_field_id = os.getenv(
            "ZENDESK_REFERENCE_FIELD_ID"
        )

        if not all([
            self.subdomain,
            self.client_id,
            self.client_secret
        ]):
            raise ValueError("Missing Zendesk OAuth configuration.")

        if not self.reference_field_id:
            raise ValueError("Missing ZENDESK_REFERENCE_FIELD_ID.")

        self.reference_field_id = int(self.reference_field_id)

        self.base_url = (
            f"https://{self.subdomain}.zendesk.com/api/v2"
        )
        self.token_url = (
            f"https://{self.subdomain}.zendesk.com/oauth/tokens"
        )

        self.session = requests.Session()
        self.access_token = None
        self.token_expiry = 0

    def _get_access_token(self):
        if (
            self.access_token
            and time.time() < self.token_expiry - 60
        ):
            return self.access_token

        response = requests.post(
            self.token_url,
            data={
                "grant_type": "client_credentials",
                "client_id": self.client_id,
                "client_secret": self.client_secret,
                "scope": (
                    "read account_settings:read "
                    "tickets:write"
                )
            },
            headers={
                "Content-Type": "application/x-www-form-urlencoded"
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()
        self.access_token = data["access_token"]
        self.token_expiry = time.time() + int(
            data.get("expires_in", 1800)
        )

        return self.access_token

    def _request(self, method, url, **kwargs):
        request_headers = kwargs.pop("headers", {}).copy()

        for attempt in range(3):
            token = self._get_access_token()

            headers = request_headers.copy()
            headers["Authorization"] = f"Bearer {token}"

            response = self.session.request(
                method,
                url,
                headers=headers,
                timeout=30,
                **kwargs
            )

            if response.status_code == 401 and attempt == 0:
                self.access_token = None
                continue

            if response.status_code == 429 or response.status_code >= 500:
                if attempt < 2:
                    try:
                        delay = min(
                            float(response.headers.get(
                                "Retry-After", 2 ** attempt
                            )),
                            30
                        )
                    except ValueError:
                        delay = 2 ** attempt

                    time.sleep(delay)
                    continue

            response.raise_for_status()
            return response

        raise RuntimeError(
            "Zendesk request failed after 3 attempts."
        )

    def create_ticket(
        self,
        title,
        description,
        reference_id=None
    ):
        ticket_data = {
            "subject": title,
            "comment": {
                "body": description
            }
        }

        if reference_id:
            ticket_data["custom_fields"] = [
                {
                    "id": self.reference_field_id,
                    "value": reference_id
                }
            ]

        response = self._request(
            "POST",
            f"{self.base_url}/tickets.json",
            json={"ticket": ticket_data}
        )

        return response.json()["ticket"]

    def get_ticket(self, ticket_id):
        response = self._request(
            "GET",
            f"{self.base_url}/tickets/{ticket_id}.json"
        )

        return response.json()["ticket"]

    def add_comment(self, ticket_id, comment):
        response = self._request(
            "PUT",
            f"{self.base_url}/tickets/{ticket_id}.json",
            json={
                "ticket": {
                    "comment": {
                        "body": comment
                    }
                }
            }
        )

        return response.json()["ticket"]
