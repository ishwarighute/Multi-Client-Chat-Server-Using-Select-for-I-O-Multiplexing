import socket
import threading
import time

HOST = "127.0.0.1"
PORT = 12345


def test_client(username, message):

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))

        client.sendall((username + "\n").encode())

        print(username, "connected")

        time.sleep(1)

        client.sendall((message + "\n").encode())

        print(username, "sent:", message)

        time.sleep(2)

    except OSError as error:
        print(username, "Error:", error)

    finally:
        client.close()


clients = []

users = [
    ("Client1", "Hello everyone!"),
    ("Client2", "How are you?"),
    ("Client3", "Welcome to our chat!")
]

for username, message in users:

    thread = threading.Thread(
        target=test_client,
        args=(username, message)
    )

    clients.append(thread)
    thread.start()

for thread in clients:
    thread.join()

print("All test clients completed.")