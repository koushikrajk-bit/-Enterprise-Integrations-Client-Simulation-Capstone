import os
from pathlib import Path
import requests
from dotenv import load_dotenv

env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(env_path)

TOKEN = os.getenv("HUBSPOT_ACCESS_TOKEN")

if not TOKEN or TOKEN == "your_hubspot_access_token":
    raise ValueError("HubSpot Service Key is missing from the root .env file.")

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

def get_contacts():
    url = "https://api.hubapi.com/crm/v3/objects/contacts"
    params = {"limit": 10, "properties": "firstname,lastname,email"}

    response = requests.get(
        url, headers=headers, params=params, timeout=30
    )
    response.raise_for_status()

    contacts = response.json().get("results", [])
    print(f"HubSpot contacts fetched: {len(contacts)}")

    for contact in contacts:
        properties = contact.get("properties", {})
        print(
            f"Name: {properties.get('firstname', '')} "
            f"{properties.get('lastname', '')} | "
            f"Email: {properties.get('email', 'Not available')}"
        )

def create_deal():
    url = "https://api.hubapi.com/crm/v3/objects/deals"

    payload = {
        "properties": {
            "dealname": "Week8 Integration Demo Deal",
            "amount": "5000",
            "dealstage": "appointmentscheduled",
            "pipeline": "default"
        }
    }

    response = requests.post(
        url, headers=headers, json=payload, timeout=30
    )
    response.raise_for_status()

    deal = response.json()
    print("\nHubSpot deal created successfully!")
    print(f"Deal ID: {deal['id']}")
    print(f"Deal Name: {deal['properties']['dealname']}")

if __name__ == "__main__":
    try:
        get_contacts()
        create_deal()
    except requests.exceptions.HTTPError as error:
        print("HubSpot API request failed.")
        print(f"HTTP error: {error}")
        print(f"Response: {error.response.text}")
    except Exception as error:
        print(f"HubSpot integration failed: {error}")
