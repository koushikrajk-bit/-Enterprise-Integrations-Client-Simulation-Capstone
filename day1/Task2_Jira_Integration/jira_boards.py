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

url = f"{BASE_URL}/rest/agile/1.0/board"

response = requests.get(
    url,
    params={"maxResults": 50},
    auth=HTTPBasicAuth(EMAIL, TOKEN),
    headers={"Accept": "application/json"},
    timeout=30
)

if not response.ok:
    print(response.status_code, response.text)
    response.raise_for_status()

boards = response.json().get("values", [])

print(f"Total accessible boards: {len(boards)}")

for board in boards:
    print("-" * 40)
    print(f"ID: {board['id']}")
    print(f"Name: {board['name']}")
    print(f"Type: {board['type']}")
