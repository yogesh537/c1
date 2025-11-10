import socket

client = socket.socket()
client.connect(('localhost', 9000))

with open("received.txt", "wb") as f:
    data = client.recv(1024)
    while data:
        f.write(data)
        data = client.recv(1024)
print("File received successfully.")
client.close()
