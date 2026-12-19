import socket
import time
import csv
from datetime import datetime

SERVER_IP = "192.168.50.22"
SERVER_PORT = 5000

TEST_CONNECTIONS = 5
DELAY = 1
TIMEOUT = 3

def test_connection():
    start_time = time.perf_counter()

    try:
        with socket.create_connection(
            (SERVER_IP, SERVER_PORT),
            timeout=TIMEOUT
        ) as client_socket:

            message = client_socket.recv(1024)

            elapsed_time = (time.perf_counter() - start_time) * 1000

            if message:
                return True, elapsed_time
            else:
                return False, elapsed_time

    except OSError:
        elapsed_time = (time.perf_counter() - start_time) * 1000
        return False, elapsed_time

def save_client_results(attempt, success, elapsed_time):
    timestamp = datetime.now().isoformat(timespec="milliseconds")

    with open("freebsd_client_results.csv", "a", newline="") as file:
        writer = csv.writer(file)

        if file.tell() == 0:
            writer.writerow([
                "Timestamp",
                "Attempt",
                "Success",
                "Response Time (ms)"
            ])

        writer.writerow([
            timestamp,
            attempt,
            success,
            round(elapsed_time, 3)
        ])

def generate_traffic():
    successful = 0

    print("Starting TCP connection tests...")

    for attempt in range(1, TEST_CONNECTIONS + 1):

        success, elapsed_time = test_connection()

        save_client_results(attempt, success, elapsed_time)

        if success:
            successful += 1

        print(
            "Attempt:", attempt,
            "| Success:", success,
            "| Response time:", round(elapsed_time, 3), "ms"
        )

        time.sleep(DELAY)

    print("\n===== Test Summary =====")
    print("Total attempts:", TEST_CONNECTIONS)
    print("Successful:", successful)
    print("Failed:", TEST_CONNECTIONS - successful)

    success_rate = (successful / TEST_CONNECTIONS) * 100

    print("Success rate:", success_rate, "%")

if __name__ == "__main__":
    generate_traffic()