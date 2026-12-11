# UDP server - sends back the contents of the requested file
from socket import socket, AF_INET, SOCK_DGRAM

PORT = 12001

server = socket(AF_INET, SOCK_DGRAM)
server.bind(("127.0.0.1", PORT))
print(f"UDP server is ready to receive on port {PORT}")

while True:
    msg, addr = server.recvfrom(2048)
    filename = msg.decode().strip()
    print(f"Client {addr} requested file: {filename}")
    try:
        with open(filename) as f:
            data = f.read()
        print("File found, sending contents")
    except FileNotFoundError:
        data = f"Error: file '{filename}' not found on server"
        print("File not found")
    server.sendto(data.encode(), addr)
