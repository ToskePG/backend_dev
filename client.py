import socket

# 1️⃣ Create a TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2️⃣ Connect to server
client_socket.connect(("127.0.0.1", 5000))

# 3️⃣ Send a message
client_socket.sendall(b"Hello, server!")

# 4️⃣ Receive server response
response = client_socket.recv(1024)
print("Server replied:", response)

# 5️⃣ Close socket
client_socket.close()
