# DNS client program 

import socket

HOST = "127.0.0.1"
PORT = 5000

# Create TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server_socket.bind((HOST, PORT))
server_socket.listen()

print("DNS Server is running...")

while True:
    client_socket, address = server_socket.accept()
    print("Client connected:", address)

    domain = client_socket.recv(4096).decode()

    try:
        ip = socket.gethostbyname(domain)
        response = "IP Address: " + ip
    except socket.gaierror:
        response = "Domain not found"

    client_socket.sendall(response.encode())

    client_socket.close()
 