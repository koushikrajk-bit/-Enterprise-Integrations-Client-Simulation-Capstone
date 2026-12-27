import os
from pathlib import Path
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)

BASE_URL = os.getenv("JIRA_BASE_URL")
EMAIL = os.getenv("JIRA_EMAIL")
TOKEN = os.getenv("JIRA_API_TOKEN")
ISSUE_KEY = "KAN-15"

auth = HTTPBasicAuth(EMAIL, TOKEN)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}


def add_comment():
    url = f"{BASE_URL}/rest/api/3/issue/{ISSUE_KEY}/comment"

    payload = {
        "body": {
            "type": "doc",
            "version": 1,
            "content": [{
                "type": "paragraph",
                "content": [{
                    "type": "text",
                    "text": "Week 8 integration demo: Jira comment added using Python REST API."
                }]
            }]
        }
    }

    response = requests.post(
        url, headers=headers, auth=auth, json=payload, timeout=30
    )
    response.raise_for_status()

    print("Comment added successfully!")


def transition_issue():
    url = f"{BASE_URL}/rest/api/3/issue/{ISSUE_KEY}/transitions"

    response = requests.get(
        url, headers=headers, auth=auth, timeout=30
    )
    response.raise_for_status()

    transitions = response.json().get("transitions", [])

    target = next(
        (
            item for item in transitions
            if item.get("to", {}).get("name", "").lower() == "in progress"
        ),
        None
    )

    if not target:
        available = [
            f"{item['name']} -> {item.get('to', {}).get('name')}"
            for item in transitions
        ]
        print("No transition to In Progress is currently available.")
        print("Available transitions:", available)
        return

    payload = {"transition": {"id": target["id"]}}

    update = requests.post(
        url, headers=headers, auth=auth, json=payload, timeout=30
    )
    update.raise_for_status()

    print("Issue transitioned to In Progress successfully!")


def verify_issue():
    url = f"{BASE_URL}/rest/api/3/issue/{ISSUE_KEY}"

    response = requests.get(
        url,
        headers=headers,
        auth=auth,
        params={"fields": "summary,status"},
        timeout=30
    )
    response.raise_for_status()

    issue = response.json()
    print("\nVerified Jira Issue:")
    print(f"Key: {issue['key']}")
    print(f"Summary: {issue['fields']['summary']}")
    print(f"Status: {issue['fields']['status']['name']}")


if __name__ == "__main__":
    try:
        add_comment()
        transition_issue()
        verify_issue()
    except requests.exceptions.HTTPError as error:
        print("Jira update failed.")
        print(f"HTTP Status: {error.response.status_code}")
        print(f"Response: {error.response.text}")
    except Exception as error:
        print(f"Error: {error}")
