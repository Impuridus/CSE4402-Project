import socket

HOST = "192.168.50.22"
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client_socket.connect((HOST, PORT))

message = client_socket.recv(1024)

print(message.decode())

client_socket.close()