import socket
import time

def run_sender():
    # Target is the receiver node
    TARGET_IP = "127.0.0.1"
    TARGET_PORT = 5001

    # Create a TCP socket
    sender_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    print(f"[SENDER] Attempting to connect to receiver at {TARGET_IP}:{TARGET_PORT}...")

    # Connect to the receiver
    sender_socket.connect((TARGET_IP, TARGET_PORT))

    print("[SENDER] Connected successfully!")

    messages = [
        "Hello Virtual Node!",
        "Distributed Systems are awesome.",
        "Ping!"
    ]

    for msg in messages:
        print(f"[SENDER] Sending: '{msg}'")
        sender_socket.send(msg.encode("utf-8"))

        # Wait for acknowledgment
        ack = sender_socket.recv(1024).decode("utf-8")
        print(f"[SENDER] Received from Receiver: {ack}")

        time.sleep(1.5)

    sender_socket.close()
    print("[SENDER] Node task finished.")


if __name__ == "__main__":
    run_sender()