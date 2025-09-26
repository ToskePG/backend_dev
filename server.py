import socket
import threading

# Global list to keep track of clients
clients = []

# Function to handle each client
def handle_client(client_socket, client_addr):
    print(f"[+] New connection: {client_addr}")
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                break  # Client disconnected
            message = f"{client_addr}: {data.decode()}"
            print(message)
            
            # Broadcast to all other clients
            for c in clients:
                if c != client_socket:
                    try:
                        c.sendall(message.encode())
                    except:
                        pass
        except ConnectionResetError:
            break

    print(f"[-] Connection closed: {client_addr}")
    clients.remove(client_socket)
    client_socket.close()

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind(("0.0.0.0", 5000))
server_socket.listen(5)
print("[*] Server listening on port 5000...")

# Main loop to accept new clients
while True:
    client_socket, client_addr = server_socket.accept()
    clients.append(client_socket)
    thread = threading.Thread(target=handle_client, args=(client_socket, client_addr))
    thread.daemon = True
    thread.start()
