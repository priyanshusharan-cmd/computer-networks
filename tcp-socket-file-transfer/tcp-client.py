# TCP client - sends a file name and prints the server's reply
from socket import socket, AF_INET, SOCK_STREAM

PORT = 12000

client = socket(AF_INET, SOCK_STREAM)
client.connect(("127.0.0.1", PORT))
filename = input("Enter file name: ")
client.send(filename.encode())

chunks = []
while True:
    part = client.recv(1024)
    if not part:
        break
    chunks.append(part)
print("\nFrom server:\n" + b"".join(chunks).decode())
client.close()
