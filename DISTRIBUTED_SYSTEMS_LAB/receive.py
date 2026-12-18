import socket

def run_receiver():
    # Define loopback IP and a unique port for the receiver
    LOOPBACK_IP = "127.0.0.1"
    PORT = 5001

    # Create a TCP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Bind the socket to the loopback address and port
    server_socket.bind((LOOPBACK_IP, PORT))

    # Listen for incoming connections
    server_socket.listen(1)

    print(f"[RECEIVER] Node started. Listening on {LOOPBACK_IP}:{PORT}...")

    # Accept a connection from a sender node
    client_socket, client_address = server_socket.accept()

    print(f"[RECEIVER] Connection established with sender at {client_address}")

    while True:
        # Receive data
        data = client_socket.recv(1024).decode("utf-8")

        if not data:
            break

        print(f"[RECEIVER] Received message: '{data}'")

        # Send acknowledgment
        ack_message = f"ACK: Message '{data}' received successfully."
        client_socket.send(ack_message.encode("utf-8"))

    client_socket.close()
    server_socket.close()
    print("[RECEIVER] Node shut down.")


if __name__ == "__main__":
    run_receiver()