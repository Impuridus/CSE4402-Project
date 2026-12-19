import subprocess
import time
import csv
from datetime import datetime


def check_connections():
    result = subprocess.run(
        ["sysctl", "-n", "net.inet.tcp.syncache.count"],
        capture_output=True,
        text=True,
        check=True
    )

    return int(result.stdout.strip())


def monitor():
    print("Monitoring FreeBSD SYN cache...")

    try:
        with open("freebsd_results.csv", "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Timestamp", "SYN Cache Entries"])

            while True:
                count = check_connections()

                timestamp = datetime.now().isoformat(
                    timespec="milliseconds"
                )

                writer.writerow([timestamp, count])
                file.flush()

                print("SYN cache entries:", count)

                time.sleep(1)

    except KeyboardInterrupt:
        print("\nMonitoring stopped")


if __name__ == "__main__":
    monitor()
