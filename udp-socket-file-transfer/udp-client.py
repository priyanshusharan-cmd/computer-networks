# UDP client - sends a file name and prints the server's reply
from socket import socket, AF_INET, SOCK_DGRAM

PORT = 12001

client = socket(AF_INET, SOCK_DGRAM)
filename = input("Enter file name: ")
client.sendto(filename.encode(), ("127.0.0.1", PORT))
data, _ = client.recvfrom(65535)
print("\nFrom server:\n" + data.decode())
client.close()
