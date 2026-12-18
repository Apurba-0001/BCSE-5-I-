import threading
import time

class RicartAgrawalaNode:
    def __init__(self, node_id, total_nodes, cluster_directory):
        self.node_id = node_id
        self.total_nodes = total_nodes
        self.cluster_directory = cluster_directory
        self.lamport_clock = 0

        # Operational states: "RELEASED", "WANTED", "HELD"
        self.state = "RELEASED"
        self.request_timestamp = 0
        self.reply_count = 0
        self.deferred_queue = []
        self.lock = threading.Lock()
        self.cs_condition = threading.Condition(self.lock)

    def request_critical_section(self):
        """Phase 1: Transition state, update timestamp, and broadcast requests."""
        with self.lock:
            self.state = "WANTED"
            self.lamport_clock += 1
            self.request_timestamp = self.lamport_clock
            self.reply_count = 0
            print(
                f"\n[Node {self.node_id}] State -> WANTED. "
                f"Generated Request Timestamp: {self.request_timestamp}"
            )

        # Broadcast request payload to all peer nodes in the cluster directory
        for peer_id in range(self.total_nodes):
            if peer_id != self.node_id:
                # Simulate light network transit delay
                time.sleep(0.02)
                self.cluster_directory[peer_id].handle_incoming_request(
                    self.node_id, self.request_timestamp
                )

        # Wait until all needed peer replies are gathered
        with self.lock:
            while self.reply_count < (self.total_nodes - 1):
                self.cs_condition.wait()

            self.state = "HELD"
            print("==========================================================")
            print(f"[Node {self.node_id}] SUCCESS: Entered Critical Section! State -> HELD")
            print("==========================================================")

    def handle_incoming_request(self, requester_id, requester_timestamp):
        """Phase 2: Evaluate incoming request against local priority parameters."""
        with self.lock:
            # Sync local Lamport clock with incoming timestamp
            self.lamport_clock = max(self.lamport_clock, requester_timestamp) + 1

            # Determine if this local node has priority over the requester
            defer_reply = (self.state == "HELD") or (
                self.state == "WANTED"
                and (
                    self.request_timestamp < requester_timestamp
                    or (
                        self.request_timestamp == requester_timestamp
                        and self.node_id < requester_id
                    )
                )
            )

            if defer_reply:
                print(
                    f"[Node {self.node_id}] Deferring reply to Node {requester_id}. "
                    f"(Local State: {self.state}, Local Timestamp: {self.request_timestamp})"
                )
                self.deferred_queue.append(requester_id)
            else:
                print(
                    f"[Node {self.node_id}] Approving request immediately from Node {requester_id}."
                )
                threading.Thread(
                    target=self.cluster_directory[requester_id].handle_incoming_reply,
                    args=(self.node_id,),
                ).start()

    def handle_incoming_reply(self, replier_id):
        """Process an incoming permission validation token."""
        with self.lock:
            self.reply_count += 1
            print(
                f"[Node {self.node_id} LOG] Received REPLY from Node {replier_id}. "
                f"Total Replies: {self.reply_count}/{self.total_nodes - 1}"
            )
            if self.reply_count == (self.total_nodes - 1):
                self.cs_condition.notify_all()

    def release_critical_section(self):
        """Phase 3: Exit critical section and flush all deferred reply tasks."""
        with self.lock:
            print(f"\n[Node {self.node_id}] Exiting Critical Section. State -> RELEASED")
            self.state = "RELEASED"
            targets_to_reply = list(self.deferred_queue)
            self.deferred_queue.clear()

        # Send delayed replies to all queued peers
        for peer_id in targets_to_reply:
            print(f" -> [Node {self.node_id}] Flushing deferred reply to Node {peer_id}")
            threading.Thread(
                target=self.cluster_directory[peer_id].handle_incoming_reply,
                args=(self.node_id,),
            ).start()


def simulate_node_worker(node_instance, delay_before_request, cs_duration):
    """Simulates a timeline loop for an independent distributed node instance."""
    time.sleep(delay_before_request)
    node_instance.request_critical_section()

    # Simulate work inside the protected critical zone area
    time.sleep(cs_duration)
    node_instance.release_critical_section()


def main():
    print("==========================================================")
    print("Distributed Systems Lab: Ricart-Agrawala Exclusion Engine")
    print("==========================================================\n")

    TOTAL_NODES = 3
    shared_cluster_directory = {}

    # Instantiate 3 virtual nodes mapped to a shared cluster tracking directory
    for i in range(TOTAL_NODES):
        shared_cluster_directory[i] = RicartAgrawalaNode(
            node_id=i, total_nodes=TOTAL_NODES, cluster_directory=shared_cluster_directory
        )

    print("[SIMULATION CONFIGURATION] Spawning 3 concurrent conflicting requests...")

    # Configure precise timeline threads to force a close race scenario
    # Node 0 requests early, Node 1 and Node 2 request nearly simultaneously right after
    t0 = threading.Thread(target=simulate_node_worker, args=(shared_cluster_directory[0], 0.0, 0.4))
    t1 = threading.Thread(target=simulate_node_worker, args=(shared_cluster_directory[1], 0.05, 0.3))
    t2 = threading.Thread(target=simulate_node_worker, args=(shared_cluster_directory[2], 0.05, 0.3))

    t0.start()
    t1.start()
    t2.start()

    t0.join()
    t1.join()
    t2.join()

    print("\nAll virtual nodes completed their timelines cleanly. Tearing down simulation environment.")


if __name__ == "__main__":
    main()