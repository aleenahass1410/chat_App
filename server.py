import socket
import threading

# Server setup
HOST = '127.0.0.1'  # localhost (change to your IP for LAN)
PORT = 55555

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()

clients = []
nicknames = []
# Display active users
def show_active_users():
    if nicknames:
        print(f"📊 Active users ({len(nicknames)}): {', '.join(nicknames)}")
    else:
        print("📊 No active users")

# Broadcast message to all clients
def broadcast(message):
    for client in clients:
        client.send(message)

# Handle messages from a client
def handle(client):
    while True:
        try:
            message = client.recv(1024)
            broadcast(message)
        except:
            index = clients.index(client)
            clients.remove(client)
            client.close()
            nickname = nicknames[index]
            broadcast(f'{nickname} left the chat!'.encode('utf-8'))
            nicknames.remove(nickname)
            show_active_users()
            break

# Accept new connections
def receive():
    print("Server is running and listening...")
    while True:
        client, address = server.accept()
        print(f"Connected with {str(address)}")

        client.send("NICK".encode('utf-8'))
        nickname = client.recv(1024).decode('utf-8')
        nicknames.append(nickname)
        clients.append(client)

        print(f"Nickname of the client is {nickname}")
        broadcast(f"{nickname} joined the chat!".encode('utf-8'))
        show_active_users()
        client.send("Connected to the server!".encode('utf-8'))

        thread = threading.Thread(target=handle, args=(client,))
        thread.start()

receive()

