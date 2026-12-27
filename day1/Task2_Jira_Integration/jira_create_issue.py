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
PROJECT = os.getenv("JIRA_PROJECT_KEY")

auth = HTTPBasicAuth(EMAIL, TOKEN)
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

def create_issue():
    url = f"{BASE_URL}/rest/api/3/issue"

    payload = {
        "fields": {
            "project": {"key": PROJECT},
            "summary": "Week 8 Python Jira Integration Demo",
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "type": "text",
                                "text": "Issue created automatically using Python and Jira REST API."
                            }
                        ]
                    }
                ]
            },
            "issuetype": {"name": "Task"}
        }
    }

    response = requests.post(
        url,
        headers=headers,
        auth=auth,
        json=payload,
        timeout=30
    )

    if not response.ok:
        print("Issue creation failed:")
        print(response.status_code, response.text)
        response.raise_for_status()

    issue = response.json()

    print("Jira issue created successfully!")
    print(f"Issue Key: {issue['key']}")
    print(f"Issue ID: {issue['id']}")
    print(f"Issue URL: {BASE_URL}/browse/{issue['key']}")

    return issue["key"]


if __name__ == "__main__":
    create_issue()
