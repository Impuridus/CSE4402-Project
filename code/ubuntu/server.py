import socket 

HOST = "192.168.50.20"
PORT = 5000
BACKLOG = 10

def accept_connections(server_socket):
    while True:
        client_socket, address = server_socket.accept()
        print("connected to:", address)
        client_socket.sendall(b"connection successful")
        client_socket.close()
def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((HOST, PORT))
    server_socket.listen(BACKLOG)
    print("server is listent on port", PORT)
    try:
        accept_connections(server_socket)
    except KeyboardInterrupt:
        print("\n server stopped")
    finally:
        server_socket.close()

if __name__ == "__main__":
    start_server()