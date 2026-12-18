# decentralised peer to peer node implementation

import socket
import threading
import time
import sys

class P2PPeer:
    def __init__(self, name, my_port, peer_ports):
        self.name = name
        self.ip = "127.0.0.1"
        self.my_port = my_port

        self.peer_ports = [int(p) for p in peer_ports if int(p) != my_port]
        self.running = True

    def start_server(self):
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((self.ip, self.my_port))
        server_socket.listen(5)

        print(
            f"[{self.name}] Server Thread active."
            f" Listening on loopback port {self.my_port}..."
        )

        while self.running:
            try:
                conn, addr = server_socket.accept()
                data = conn.recv(1024).decode("utf-8")

                if data:
                    print(f"\n[{self.name} ALERT] Incoming Broadcast Received: {data}")

                conn.close()

            except Exception:
                break

        server_socket.close()

    def broadcast_message(self, message):
        formatted_msg = f"<{self.name} via Port {self.my_port}>: {message}"

        print(
            f"\n[{self.name}] Initiating mesh broadcast "
            f"to target ports: {self.peer_ports}"
        )

        for target_port in self.peer_ports:
            try:
                client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                client_socket.connect((self.ip, target_port))
                client_socket.sendall(formatted_msg.encode("utf-8"))
                client_socket.close()

                print(
                    f"-> Packet successfully delivered to peer socket "
                    f"at port {target_port}"
                )

            except ConnectionRefusedError:
                print(
                    f"-> [Node Status: Offline] "
                    f"Target port {target_port} unreachable. Skipping."
                )


def main():
    if len(sys.argv) < 4:
        print(
            "Syntax Error! Usage:\n"
            "python p2p_node.py <NodeName> <MyPort> "
            "<List of all system network ports>"
        )
        print(
            "Example:\n"
            "python p2p_node.py PeerA 8000 8000 8001 8002"
        )
        sys.exit(1)

    node_name = sys.argv[1]
    my_port = int(sys.argv[2])
    all_network_ports = sys.argv[3:]

    # Instantiate the decentralized peer node
    peer = P2PPeer(node_name, my_port, all_network_ports)

    # Launch server thread
    server_thread = threading.Thread(
        target=peer.start_server,
        daemon=True
    )
    server_thread.start()

    # Pause briefly to allow server startup
    time.sleep(0.5)

    print(f"\n--- {node_name} Control Terminal Initialized ---")
    print("Type your message text and press Enter to broadcast to the network.")
    print("Type 'exit' to terminate the peer instance cleanly.\n")

    try:
        while True:
            user_input = input(f"[{node_name} Console Input]: ")

            if user_input.strip().lower() == "exit":
                print(f"[{node_name}] Tearing down local network interfaces...")
                peer.running = False
                break

            elif user_input.strip():
                peer.broadcast_message(user_input)

    except KeyboardInterrupt:
        print(f"\n[{node_name}] Process terminated.")


if __name__ == "__main__":
    main()