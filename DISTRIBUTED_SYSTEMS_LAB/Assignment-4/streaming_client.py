import socket
import sys
import time
LOOPBACK_IP = "127.0.0.1"
PORT = 9500
BUFFER_SIZE = 4096
def request_file_stream(client_id, filename):
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        print(f"[{client_id}] Connecting to stream server at {LOOPBACK_IP}:{PORT}...")
        client.connect((LOOPBACK_IP, PORT))
        # Step 1: Send file request
        client.send(filename.encode("utf-8"))
        # Step 2: Receive server response
        response = client.recv(1024).decode("utf-8")
        if response.startswith("FOUND"):
            file_size = int(response.split(":")[1])
            print(
                f"[{client_id}] File found. Total size to receive: "
                f"{file_size} bytes."
            )
            # Notify server to begin streaming
            client.send("READY".encode("utf-8"))
            output_filename = f"downloaded_{client_id}_{filename}"
            bytes_received = 0
            start_time = time.time()
            # Receive file
            with open(output_filename, "wb") as f:
                while bytes_received < file_size:

                    chunk = client.recv(BUFFER_SIZE)
                    if not chunk:
                        break
                    f.write(chunk)
                    bytes_received += len(chunk)
            duration = time.time() - start_time
            print(
                f"[{client_id}] Success! Stream assembled completely into "
                f"'{output_filename}'"
            )
            print(
                f"[{client_id}] Metrics: Transferred "
                f"{bytes_received} bytes in {duration:.3f}s"
            )
        else:
            print(f"[{client_id} Server Error]: {response}")
    except ConnectionRefusedError:
        print(f"[{client_id}] Error: Streaming server is offline.")
    finally:
        client.close()
if __name__ == "__main__":
    client_id = sys.argv[1] if len(sys.argv) > 1 else "ClientNode"
    target_file = (
        sys.argv[2] if len(sys.argv) > 2 else "distributed_data.txt"
    )
    request_file_stream(client_id, target_file)
