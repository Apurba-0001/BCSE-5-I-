import threading
import time
import random


class DistributedNode:
    def __init__(self, node_id, network_router):
        self.node_id = node_id
        self.logical_clock = 0
        self.network_router = network_router
        self.lock = threading.Lock()

    def execute_internal_event(self):
        """Rule 1: Increment local clock by 1 for an internal action."""
        with self.lock:
            self.logical_clock += 1
            print(
                f"[Node {self.node_id}] Internal Event executed. "
                f"Local Clock -> {self.logical_clock}"
            )

    def send_msg(self, target_node_id):
        """Rule 2: Increment clock locally, then transmit data with the timestamp attached."""
        with self.lock:
            self.logical_clock += 1
            current_timestamp = self.logical_clock

            print(
                f"[Node {self.node_id}] Sending message to Node "
                f"{target_node_id} with Timestamp: {current_timestamp}"
            )

        # Route the message through our simulated network environment
        self.network_router.route_message(
            self.node_id,
            target_node_id,
            current_timestamp
        )

    def receive_msg(self, sender_id, sender_timestamp):
        """Rule 3: Update local clock to max(local, sender) + 1 upon message receipt."""
        with self.lock:
            old_clock = self.logical_clock

            # Apply Lamport's max synchronization calculation
            self.logical_clock = max(
                self.logical_clock,
                sender_timestamp
            ) + 1

            print(
                f" -> [Node {self.node_id} ALERT] Received message from "
                f"Node {sender_id} "
                f"(Sent Timestamp: {sender_timestamp})"
            )

            print(
                f" Clock Synchronization: max({old_clock}, "
                f"{sender_timestamp}) + 1 = Updated Clock: "
                f"{self.logical_clock}"
            )


class SimulatedNetworkRouter:
    def __init__(self):
        self.node_directory = {}

    def register_nodes(self, nodes_dict):
        self.node_directory = nodes_dict

    def route_message(self, sender_id, receiver_id, timestamp):
        """Simulates network latency before delivering the message."""
        # Simulate an asynchronous delivery delay over the network
        delay = random.uniform(0.2, 0.5)

        def deliver():
            time.sleep(delay)

            if receiver_id in self.node_directory:
                self.node_directory[receiver_id].receive_msg(
                    sender_id,
                    timestamp
                )

        threading.Thread(target=deliver).start()


def run_node_alpha_timeline(node_alpha):
    """Simulates a timeline of actions for Node 0."""
    time.sleep(0.1)

    node_alpha.execute_internal_event()  # Event A1

    time.sleep(0.2)

    node_alpha.send_msg(target_node_id=1)  # Event A2 (Sends to Beta)

    time.sleep(0.4)

    node_alpha.execute_internal_event()  # Event A3


def run_node_beta_timeline(node_beta):
    """Simulates a timeline of actions for Node 1."""
    time.sleep(0.05)

    node_beta.execute_internal_event()  # Event B1

    # Waits to naturally receive the message from Node 0 here...
    time.sleep(0.5)

    node_beta.send_msg(target_node_id=0)  # Event B2 (Sends back to Alpha)


def main():
    print("==========================================================")
    print("Distributed Systems Lab: Lamport's Logical Clock Simulator")
    print("==========================================================\n")

    # 1. Initialize the global simulated network router
    router = SimulatedNetworkRouter()

    # 2. Spin up two distinct virtual distributed nodes
    node_alpha = DistributedNode(
        node_id=0,
        network_router=router
    )

    node_beta = DistributedNode(
        node_id=1,
        network_router=router
    )

    # Map nodes to the router directory for discovery lookup
    router.register_nodes({
        0: node_alpha,
        1: node_beta
    })

    # 3. Create independent threads to run concurrent timelines
    thread_a = threading.Thread(
        target=run_node_alpha_timeline,
        args=(node_alpha,)
    )

    thread_b = threading.Thread(
        target=run_node_beta_timeline,
        args=(node_beta,)
    )

    print("[SYSTEM EXECUTION INITIATED] Running parallel node actions...\n")

    thread_a.start()
    thread_b.start()

    # Wait for timelines to complete their operational runs
    thread_a.join()
    thread_b.join()

    # Give outstanding network packets a moment to settle down
    time.sleep(1.0)

    print("\n----------------------------------------------------------")
    print("Final Process States:")
    print(
        f"Node 0 (Alpha) Final Logical Clock Value: "
        f"{node_alpha.logical_clock}"
    )
    print(
        f"Node 1 (Beta) Final Logical Clock Value: "
        f"{node_beta.logical_clock}"
    )
    print("----------------------------------------------------------")

    print("\nTearing down tracking simulation environment.")


if __name__ == "__main__":
    main()