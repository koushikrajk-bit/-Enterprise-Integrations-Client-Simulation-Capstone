import json
import subprocess

SF_CLI = r"C:\Program Files\sf\bin\sf.cmd"

def get_accounts():
    query = (
        "SELECT Id, Name, Industry "
        "FROM Account "
        "ORDER BY CreatedDate DESC "
        "LIMIT 10"
    )

    command = (
        f"& '{SF_CLI}' data query "
        f"--query '{query}' "
        "--target-org week8dev "
        "--json"
    )

    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr or result.stdout)

    response = json.loads(result.stdout)

    if response.get("status") != 0:
        raise RuntimeError(response.get("message", "SOQL query failed"))

    accounts = response["result"]["records"]

    print("Salesforce OAuth connection successful!")
    print(f"\nSOQL: {len(accounts)} accounts fetched")

    for account in accounts:
        print(
            f"Name: {account.get('Name')} | "
            f"Industry: {account.get('Industry') or 'Not specified'}"
        )

    if len(accounts) < 10:
        print("Note: Fewer than 10 accounts exist in this org.")

    return accounts


if __name__ == "__main__":
    try:
        get_accounts()
    except Exception as error:
        print("Salesforce integration failed.")
        print(f"Error: {error}")
