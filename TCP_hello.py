#********************Server******************
import socket

server = socket.socket()
server.bind(('localhost', 9999))
server.listen(1)
print("Server is waiting for connection...")

conn, addr = server.accept()
print("Connected with", addr)

data = conn.recv(1024).decode()
print("Client says:", data)
conn.send("Hello Client!".encode())

conn.close()


#**********************************Client*******************************

import socket

client = socket.socket()
client.connect(('localhost', 9999))

client.send("Hello Server!".encode())
reply = client.recv(1024).decode()
print("Server replied:", reply)

client.close()
