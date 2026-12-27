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

BOARD_ID = 2

url = f"{BASE_URL}/rest/agile/1.0/board/{BOARD_ID}/sprint"

response = requests.get(
    url,
    params={"maxResults": 50},
    auth=HTTPBasicAuth(EMAIL, TOKEN),
    headers={"Accept": "application/json"},
    timeout=30
)

if not response.ok:
    print("Failed to retrieve sprints:")
    print(response.status_code, response.text)
    response.raise_for_status()

data = response.json()
sprints = data.get("values", [])

print("Jira sprints retrieved successfully!")
print(f"Total sprints: {len(sprints)}")

for sprint in sprints:
    print("-" * 50)
    print(f"Sprint ID: {sprint['id']}")
    print(f"Sprint Name: {sprint['name']}")
    print(f"State: {sprint['state']}")
    print(f"Start Date: {sprint.get('startDate', 'Not set')}")
    print(f"End Date: {sprint.get('endDate', 'Not set')}")
