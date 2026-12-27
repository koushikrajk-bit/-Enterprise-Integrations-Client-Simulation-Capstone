import json
import subprocess

SF_CLI = r"C:\Program Files\sf\bin\sf.cmd"
ORG = "week8dev"


def run_sf(command):
    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        raise RuntimeError(result.stderr or result.stdout)

    response = json.loads(result.stdout)

    if response.get("status") != 0:
        raise RuntimeError(response.get("message", "Salesforce command failed"))

    return response["result"]


def main():
    # Create a Contact
    create_command = (
        f"& '{SF_CLI}' data create record "
        "--sobject Contact "
        '--values "FirstName=\'Koushik\' LastName=\'Week8 Demo Contact\' '
        'Email=\'week8.demo@example.com\' Title=\'Initial Role\'" '
        f"--target-org {ORG} --json"
    )

    created = run_sf(create_command)
    contact_id = created["id"]

    print("Contact created successfully!")
    print(f"Contact ID: {contact_id}")

    # Update the same Contact
    update_command = (
        f"& '{SF_CLI}' data update record "
        f"--sobject Contact --record-id {contact_id} "
        '--values "Title=\'Updated Integration Contact\'" '
        f"--target-org {ORG} --json"
    )

    run_sf(update_command)
    print("Contact updated successfully!")

    # Verify the updated Contact
    query = (
        "SELECT Id, FirstName, LastName, Email, Title "
        f"FROM Contact WHERE Id = '{contact_id}'"
    )

    query_command = (
        f"& '{SF_CLI}' data query --query \"{query}\" "
        f"--target-org {ORG} --json"
    )

    result = run_sf(query_command)

    print("\nVerified Contact:")
    for contact in result["records"]:
        print(f"Name: {contact['FirstName']} {contact['LastName']}")
        print(f"Email: {contact['Email']}")
        print(f"Title: {contact['Title']}")
        print(f"ID: {contact['Id']}")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("Contact integration failed.")
        print(f"Error: {error}")
