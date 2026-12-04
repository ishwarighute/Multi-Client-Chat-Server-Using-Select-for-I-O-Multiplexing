import socket
import select
import sys

HOST = '127.0.0.1'
PORT = 12345

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server_socket.bind((HOST, PORT))
server_socket.listen()

print("===================================")
print("   MULTI-CLIENT CHAT SERVER")
print("===================================")
print(f"Server started on {HOST}:{PORT}")
print("Waiting for clients...\n")

clients = []
client_names = {}
client_buffers = {}


def broadcast(message):
    """Send a message to all connected clients."""

    for client in clients[:]:
        try:
            client.sendall(message)
        except OSError:
            remove_client(client)


def remove_client(client):
    """Remove disconnected clients safely."""

    if client in clients:
        name = client_names.get(client, "Unknown")

        clients.remove(client)
        client_names.pop(client, None)
        client_buffers.pop(client, None)

        client.close()

        print(f"{name} disconnected.")

        broadcast(f"{name} left the chat.\n".encode("utf-8"))


try:
    while True:

        # Monitor server and all client sockets
        readable, _, exceptional = select.select(
            [server_socket] + clients,
            [],
            clients,
            1
        )

        # Handle socket errors
        for client in exceptional:
            remove_client(client)

        for current_socket in readable:

            # New client connection
            if current_socket == server_socket:

                client_socket, address = server_socket.accept()

                clients.append(client_socket)
                client_buffers[client_socket] = b""

                print(f"New connection: {address}")

            else:

                try:
                    data = current_socket.recv(4096)

                    if not data:
                        remove_client(current_socket)
                        continue

                    client_buffers[current_socket] += data

                    while b"\n" in client_buffers[current_socket]:

                        raw_message, client_buffers[current_socket] = (
                            client_buffers[current_socket].split(b"\n", 1)
                        )

                        message = raw_message.decode(
                            "utf-8", errors="replace"
                        ).strip()

                        if not message:
                            continue

                        # First message is the client's username
                        if current_socket not in client_names:

                            name = message[:30]
                            client_names[current_socket] = name

                            print(f"{name} joined the chat.")

                            broadcast(
                                f"{name} joined the chat.\n".encode("utf-8")
                            )

                        else:

                            name = client_names[current_socket]

                            formatted_message = f"{name}: {message}\n"

                            print(formatted_message.strip())

                            broadcast(
                                formatted_message.encode("utf-8")
                            )

                except (ConnectionResetError, OSError):
                    remove_client(current_socket)

except KeyboardInterrupt:
    print("\nServer shutting down...")

finally:

    for client in clients[:]:
        client.close()

    server_socket.close()

    print("Server closed successfully.")