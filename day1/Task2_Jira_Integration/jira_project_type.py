import os
from pathlib import Path
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parents[2] / ".env")

url = f"{os.getenv('JIRA_BASE_URL')}/rest/api/3/project/{os.getenv('JIRA_PROJECT_KEY')}"

response = requests.get(
    url,
    auth=HTTPBasicAuth(
        os.getenv("JIRA_EMAIL"),
        os.getenv("JIRA_API_TOKEN")
    ),
    headers={"Accept": "application/json"},
    timeout=30
)

if not response.ok:
    print(response.status_code, response.text)
    response.raise_for_status()

project = response.json()

print("Project Name:", project.get("name"))
print("Project Key:", project.get("key"))
print("Project Type:", project.get("projectTypeKey"))
print("Project Style:", project.get("style"))
