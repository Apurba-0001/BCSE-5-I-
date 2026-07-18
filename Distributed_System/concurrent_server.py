import socket
import threading
def handle_client(client_socket,client_address):
    thread_name = threading.current_thread().name
    print(f"[{thread_name}] Handling client {client_address}")

    try:
        while True:
            data = client_socket.recv(1024).decode("UTF-8")
            if not data:
                print(f"[{thread_name}] Client {client_address} disconnected")
                break
            print(f"[{thread_name}] Received: '{data}' from {client_address}")

            response = f"Server Echo ({thread_name}): {data}"
            client_socket.send(response.encode("utf-8"))

    except ConnectionResetError:
        print(f"[{thread_name}] Client {client_address} disconnected abruptly.")

    finally:
        client_socket.close()

def run_concurrent_server():
    LOOPBACK_IP = "127.0.0.1"
    PORT = 7000

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((LOOPBACK_IP, PORT))
    server_socket.listen(10)

    print(f"Concurrent server listening on {LOOPBACK_IP}:{PORT}")

    try:
        while True:
            client_socket, client_address = server_socket.accept()
            client_thread = threading.Thread(target=handle_client, args=(client_socket, client_address))
            client_thread.start()

    except KeyboardInterrupt:
        print("Server shutting down...")

    finally:
        server_socket.close()

if __name__ == "__main__":
    run_concurrent_server()