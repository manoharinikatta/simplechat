import socket

host = '127.0.0.1'
port = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((host, port))

while True:
    msg = input("Client: ")
    client_socket.send(msg.encode())
    data = client_socket.recv(1024).decode()
    print("Server:", data)

client_socket.close()
