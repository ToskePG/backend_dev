import socket

# 1️⃣ Create a socket (IPv4, TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2️⃣ Allow quick reuse of the port
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# 3️⃣ Bind to all interfaces on port 5000
server_socket.bind(("0.0.0.0", 5000))

# 4️⃣ Start listening (backlog=5)
server_socket.listen(5)
print("Server listening on port 5000...")

while True:
    # 5️⃣ Accept a new connection (blocking)
    client_socket, client_addr = server_socket.accept()
    print(f"New connection from {client_addr}")

    # 6️⃣ Receive data (blocking)
    data = client_socket.recv(1024)  # max 1024 bytes
    print(f"Received from {client_addr}: {data}")

    # 7️⃣ Echo back to the client
    client_socket.sendall(b"Server echo: " + data)

    # 8️⃣ Close client connection (one-shot)
    client_socket.close()
