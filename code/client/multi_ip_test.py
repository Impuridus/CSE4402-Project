import socket

HOST = "192.168.50.22"
PORT = 5000

source_ips = [
    "192.168.50.10",
    "192.168.50.11",
    "192.168.50.12"
]

for ip in source_ips:
    try:
        with socket.create_connection(
            (HOST, PORT),
            timeout=3,
            source_address=(ip, 0)
        ) as client:
            response = client.recv(1024)
            print(f"Source: {ip} | Success: {response.decode()}")
    except OSError as e:
        print(f"Source: {ip} | Failed: {e}")