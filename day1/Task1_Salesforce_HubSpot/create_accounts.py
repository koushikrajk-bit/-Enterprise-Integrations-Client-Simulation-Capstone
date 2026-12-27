import json
import subprocess

SF_CLI = r"C:\Program Files\sf\bin\sf.cmd"

accounts = [
    ("Week8 Demo Account 01", "Technology"),
    ("Week8 Demo Account 02", "Finance"),
    ("Week8 Demo Account 03", "Healthcare"),
    ("Week8 Demo Account 04", "Education"),
    ("Week8 Demo Account 05", "Retail"),
    ("Week8 Demo Account 06", "Manufacturing"),
    ("Week8 Demo Account 07", "Telecommunications"),
    ("Week8 Demo Account 08", "Energy"),
    ("Week8 Demo Account 09", "Transportation"),
    ("Week8 Demo Account 10", "Media"),
]

for name, industry in accounts:
    command = (
        f"& '{SF_CLI}' data create record "
        f"--sobject Account "
        f"--values \"Name='{name}' Industry='{industry}'\" "
        f"--target-org week8dev --json"
    )

    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(f"FAILED: {name}")
        print(result.stderr or result.stdout)
        continue

    response = json.loads(result.stdout)

    if response.get("status") == 0:
        print(f"CREATED: {name} | {industry}")
    else:
        print(f"FAILED: {name}")
        print(response.get("message", "Unknown error"))

print("\nSample Account creation finished.")
