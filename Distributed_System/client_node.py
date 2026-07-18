import socket
import time
import sys

def run_client_node(node_name):
    TARGET_IP = "127.0.0.1"
    TARGET_PORT = 7000

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((TARGET_IP, TARGET_PORT))
        print(f"[{node_name}]Connected to the server.")

        for i in range(1,4):
            message =f"Ping#{i} from {node_name}"
            print(f"[{node_name}] Sending: '{message}'")
            client_socket.send(message.encode("utf-8"))

            reply = client_socket.recv(1024).decode("utf-8")
            print(f"[{node_name}] Received: '{reply}'")         

            time.sleep(2)

    except ConnectionRefusedError:
        print(f"[{node_name}] Connection failed. Start the server first.")
    
    finally:
        client_socket.close()
        print(f"[{node_name}] Scoket closed.")

if __name__ == "__main__":
    if len(sys.argv)>1:
        name = sys.argv[1]
    else:
        name="Node_X"
    run_client_node(name)