import os
from pathlib import Path
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)

BASE_URL = os.getenv("JIRA_BASE_URL")
EMAIL = os.getenv("JIRA_EMAIL")
API_TOKEN = os.getenv("JIRA_API_TOKEN")

if not all([BASE_URL, EMAIL, API_TOKEN]):
    raise ValueError("Jira credentials are missing from .env")

auth = HTTPBasicAuth(EMAIL, API_TOKEN)

headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

def test_connection():
    url = f"{BASE_URL}/rest/api/3/myself"

    response = requests.get(
        url,
        headers=headers,
        auth=auth,
        timeout=30
    )

    response.raise_for_status()
    user = response.json()

    print("Jira connection successful!")
    print(f"Display Name: {user.get('displayName')}")
    print(f"Account ID: {user.get('accountId')}")


if __name__ == "__main__":
    try:
        test_connection()
    except requests.exceptions.HTTPError as error:
        print("Jira authentication failed.")
        print(f"HTTP Status: {error.response.status_code}")
        print(f"Response: {error.response.text}")
    except Exception as error:
        print(f"Jira connection failed: {error}")
