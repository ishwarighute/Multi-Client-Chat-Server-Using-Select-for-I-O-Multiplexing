import logging

logging.basicConfig(
    filename="chat_history.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)


def log_connection(username):
    logging.info(f"{username} connected to server")


def log_disconnection(username):
    logging.info(f"{username} disconnected from server")


def log_message(username, message):
    logging.info(f"{username}: {message}")


def log_server(message):
    logging.info(f"SERVER: {message}")