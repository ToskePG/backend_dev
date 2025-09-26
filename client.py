import socket
import threading

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            print(data.decode())
        except:
            break

# Connect to server
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect(("127.0.0.1", 5000))

# Start receiving thread
threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

# Main loop to send messages
while True:
    msg = input()
    if msg.lower() == "exit":
        break
    client_socket.sendall(msg.encode())

client_socket.close()
