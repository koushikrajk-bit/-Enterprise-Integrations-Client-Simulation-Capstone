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
headers = {"Accept": "application/json"}

def search_issues():
    url = f"{BASE_URL}/rest/api/3/search/jql"

    jql = (
        f'project = {PROJECT} AND status = "To Do" '
        "ORDER BY created DESC"
    )

    payload = {
        "jql": jql,
        "maxResults": 10,
        "fields": ["summary", "status", "created", "issuetype"]
    }

    response = requests.post(
        url,
        headers=headers,
        auth=auth,
        json=payload,
        timeout=30
    )

    if not response.ok:
        print("JQL search failed:")
        print(response.status_code, response.text)
        response.raise_for_status()

    data = response.json()
    issues = data.get("issues", [])

    print("JQL query executed successfully!")
    print(f"Query: {jql}")
    print(f"Total matching issues: {data.get('total', len(issues))}")

    for issue in issues:
        fields = issue["fields"]
        print("-" * 50)
        print(f"Key: {issue['key']}")
        print(f"Summary: {fields['summary']}")
        print(f"Status: {fields['status']['name']}")
        print(f"Created: {fields['created']}")

if __name__ == "__main__":
    try:
        search_issues()
    except Exception as error:
        print(f"JQL search failed: {error}")
