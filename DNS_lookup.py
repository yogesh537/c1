import socket

host = input("Enter hostname or IP: ")

try:
    ip = socket.gethostbyname(host)
    print(f"IP address of {host} is: {ip}")
    print(f"Reverse lookup of {ip} is: {socket.gethostbyaddr(ip)[0]}")
except Exception as e:
    print("Error:", e)
