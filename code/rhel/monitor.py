import subprocess
import time
import csv
from datetime import datetime

def save_results(pending_count, statistics):
    timestamp = datetime.now().isoformat(timespec="milliseconds")

    with open("rhel_results.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "Timestamp",
                "Pending Connections",
                "SYN Cookies Sent",
                "SYN Cookies Received",
                "SYN Cookies Failed",
                "Listen Overflows",
                "Listen Drops"
            ])

        writer.writerow([
            timestamp,
            pending_count,
            statistics.get("TcpExtSyncookiesSent", "N/A"),
            statistics.get("TcpExtSyncookiesRecv", "N/A"),
            statistics.get("TcpExtSyncookiesFailed", "N/A"),
            statistics.get("TcpExtListenOverflows", "N/A"),
            statistics.get("TcpExtListenDrops", "N/A")
        ])

def check_tcp_statistics():
    result = subprocess.run(
        ["nstat", "-az"],
        capture_output=True,
        text=True,
        check=True
    )

    statistics = {}

    for line in result.stdout.splitlines():
        parts = line.split()

        if len(parts) >= 2:
            if parts[0] in [
                "TcpExtSyncookiesSent",
                "TcpExtSyncookiesRecv",
                "TcpExtSyncookiesFailed",
                "TcpExtListenOverflows",
                "TcpExtListenDrops"
            ]:
                statistics[parts[0]] = int(parts[1])

    return statistics

def monitor():
    print("Monitoring TCP pending connections...")

    try:
        while True:
            pending_count = check_connections()

            statistics = check_tcp_statistics()

            save_results(pending_count, statistics)

            print(
                "Pending:", pending_count,
                "| Cookies sent:", statistics.get("TcpExtSyncookiesSent", "N/A"),
                "| Overflows:", statistics.get("TcpExtListenOverflows", "N/A"),
                "| Drops:", statistics.get("TcpExtListenDrops", "N/A")
            )

            time.sleep(1)

    except KeyboardInterrupt:
        print("\nMonitoring stopped")
        
def check_connections():
    result = subprocess.run(
        ["ss", "-nt", "state", "syn-recv", "sport = :5000"],
        capture_output=True,
        text=True,
        check=True
    )

    connections = result.stdout.strip().splitlines()

    pending_count = max(0, len(connections) - 1)

    return pending_count

if __name__ == "__main__":
    monitor()