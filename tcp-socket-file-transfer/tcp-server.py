# TCP server - sends back the contents of the requested file
from socket import socket, AF_INET, SOCK_STREAM

PORT = 12000

server = socket(AF_INET, SOCK_STREAM)
server.bind(("127.0.0.1", PORT))
server.listen(1)
print(f"TCP server is ready to receive on port {PORT}")

while True:
    conn, addr = server.accept()
    filename = conn.recv(1024).decode().strip()
    print(f"Client {addr} requested file: {filename}")
    try:
        with open(filename) as f:
            data = f.read()
        print("File found, sending contents")
    except FileNotFoundError:
        data = f"Error: file '{filename}' not found on server"
        print("File not found")
    conn.sendall(data.encode())
    conn.close()
