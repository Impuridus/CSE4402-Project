import subprocess
import time
import csv
from datetime import datetime


def check_connections():
    command = (
        "@(Get-NetTCPConnection -ErrorAction Stop | "
        "Where-Object { $_.LocalPort -eq 5000 -and "
        "$_.State -eq 'SynReceived' }).Count"
    )

    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True,
        check=True
    )

    return int(result.stdout.strip())


def save_results(pending_count):
    timestamp = datetime.now().isoformat(timespec="milliseconds")

    with open("windows_results.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "Timestamp",
                "Pending Connections"
            ])

        writer.writerow([timestamp, pending_count])


def monitor():
    print("Monitoring TCP pending connections...")

    try:
        while True:
            pending_count = check_connections()

            save_results(pending_count)

            print("Pending connections:", pending_count)

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nMonitoring stopped")


if __name__ == "__main__":
    monitor()