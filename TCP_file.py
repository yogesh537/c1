#**************************************Server************************************

import socket

server = socket.socket()
server.bind(('localhost', 9000))
server.listen(1)
print("Server ready to send file...")

conn, addr = server.accept()
print("Connected with", addr)

with open("sample.txt", "rb") as f:
    data = f.read(1024)
    while data:
        conn.send(data)
        data = f.read(1024)
print("File sent successfully.")
conn.close()



#******************************************Client*****************************************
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
