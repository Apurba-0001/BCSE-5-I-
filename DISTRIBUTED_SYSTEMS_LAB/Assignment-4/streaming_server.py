import socket
import threading
import os

LOOPBACK_IP="127.0.0.1"
PORT=9500
BUFFER_SIZE=4096
def stream_handler(client_socket,client_address):
    """Worker Thread Routine:Dedicated entirely to streaming a file to one client."""
    thread_name=threading.current_thread().name
    print(f"[{thread_name}]Connection to client node at:{client_address}")
    try:
        requested_file=client_socket.recv(1024).decode("utf-8").strip()
        print(f"[{thread_name}]Client requested file:{requested_file}'")
        if os.path.exists(requested_file) and os.path.isfile(requested_file):
            file_size = os.path.getsize(requested_file)
            client_socket.send(f"FOUND:{file_size}".encode("utf-8"))
            # Wait for client acknowledgment
            client_socket.recv(1024)
            print(
                f"[{thread_name}] Starting stream transmission for "
                f"'{requested_file}' ({file_size} bytes)..."
            )
            # Step 2: Stream the file sequentially in chunks
            with open(requested_file, "rb") as f:
                while True:
                    chunk = f.read(BUFFER_SIZE)
                    if not chunk:
                        break
                    client_socket.sendall(chunk)
            print(f"[{thread_name}] Streaming complete for {client_address}.")
        else:
            client_socket.send("ERROR: File not found on server.".encode("utf-8"))
    except ConnectionResetError:
        print(f"[{thread_name}] Client {client_address} disconnected abruptly.")
    finally:
        client_socket.close()
def run_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((LOOPBACK_IP, PORT))
    server.listen(10)
    print(f"[STREAM SERVER STARTED] Listening at {LOOPBACK_IP}:{PORT}...")
    client_count = 0


    try:
        while True:
            client_socket, client_address = server.accept()
            client_count += 1
            # Create a worker thread
            worker = threading.Thread(
                target=stream_handler,
                args=(client_socket, client_address),
                name=f"StreamWorker-{client_count}",
            )
            worker.daemon = True
            worker.start()
            print(
                f"[MAIN LOOP] Spawned StreamWorker-{client_count}. "
                "Instantly ready for next connection."
            )
    except KeyboardInterrupt:
        print("\nStopping streaming server.")
    finally:
        server.close()
if __name__ == "__main__":
    # Create a sample file if it doesn't exist
    if not os.path.exists("distributed_data.txt"):
        with open("distributed_data.txt", "w") as f:
            f.write("Distributed Systems Protocol Content.\n" * 50000)
    run_server()
