import os
import time
from pathlib import Path

import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

from ticket_client import TicketClient

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)


class ServiceNowClient(TicketClient):

    def __init__(self):
        self.instance_url = os.getenv("SERVICENOW_INSTANCE_URL", "").rstrip("/")
        self.username = os.getenv("SERVICENOW_USERNAME")
        self.password = os.getenv("SERVICENOW_PASSWORD")

        if not all([self.instance_url, self.username, self.password]):
            raise ValueError("Missing ServiceNow configuration in root .env file.")

        self.url = f"{self.instance_url}/api/now/table/incident"

        self.session = requests.Session()
        self.session.auth = HTTPBasicAuth(self.username, self.password)
        self.session.headers.update({
            "Accept": "application/json",
            "Content-Type": "application/json"
        })

    def _request(self, method, url, **kwargs):
        for attempt in range(3):
            response = self.session.request(
                method, url, timeout=30, **kwargs
            )

            if response.status_code == 429 or response.status_code >= 500:
                if attempt < 2:
                    try:
                        delay = min(
                            float(response.headers.get("Retry-After", 2 ** attempt)),
                            30
                        )
                    except ValueError:
                        delay = 2 ** attempt

                    time.sleep(delay)
                    continue

            response.raise_for_status()
            return response

        raise RuntimeError("ServiceNow request failed after 3 attempts.")

    def create_ticket(self, title, description):
        response = self._request(
            "POST",
            self.url,
            json={
                "short_description": title,
                "description": description
            }
        )
        return response.json()["result"]

    def get_ticket(self, ticket_id):
        response = self._request(
            "GET",
            f"{self.url}/{ticket_id}"
        )
        return response.json()["result"]

    def add_comment(self, ticket_id, comment):
        response = self._request(
            "PATCH",
            f"{self.url}/{ticket_id}",
            json={"comments": comment}
        )
        return response.json()["result"]
