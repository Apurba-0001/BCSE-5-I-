import threading
import time
import uuid

class VirtualDataNode:
    def __init__(self, node_id):
        self.node_id = node_id
        # Simulated local block storage
        self.storage_disk = {}
        self.is_alive = True
        self.lock = threading.Lock()

    def store_block(self, block_id, data_chunk):
        """Simulate writing a block segment to local storage."""
        with self.lock:
            if not self.is_alive:
                return False

            self.storage_disk[block_id] = data_chunk
            print(
                f"[DataNode-{self.node_id}] Successfully wrote "
                f"Block '{block_id}' to local disk."
            )
            return True

    def get_block_report(self):
        """Return the IDs of blocks stored on this node."""
        with self.lock:
            if not self.is_alive:
                return []
            return list(self.storage_disk.keys())

class VirtualNameNode:
    def __init__(self, datanodes, replication_factor=2):
        self.datanodes = datanodes
        self.replication_factor = replication_factor

        # Map file paths to their block IDs.
        self.file_namespace = {}

        # Map block IDs to DataNode IDs storing their replicas.
        self.block_routing_table = {}
        self.lock = threading.Lock()

    def upload_file(self, filename, raw_data):
        """Chunk a file, allocate blocks, and replicate them."""
        with self.lock:
            print(
                f"\n[NameNode] INCOMING UPLOAD: Requesting space for "
                f"'{filename}' ({len(raw_data)} chars)."
            )

            # Use 15-character chunks for this simulation.
            chunks = [
                raw_data[i:i + 15]
                for i in range(0, len(raw_data), 15)
            ]
            block_ids = []

            for index, chunk in enumerate(chunks):
                block_id = f"blk_{uuid.uuid4().hex[:8]}"
                block_ids.append(block_id)
                self.block_routing_table[block_id] = []

                print(
                    f"[NameNode] Processing Block {index} ({block_id}). "
                    "Selecting replica target nodes..."
                )

                active_nodes = [
                    node_id
                    for node_id, node in self.datanodes.items()
                    if node.is_alive
                ]

                if len(active_nodes) < self.replication_factor:
                    print(
                        "[NameNode CRITICAL] Insufficient healthy DataNodes "
                        "to satisfy replication factor!"
                    )
                    return False

                # Select the first available nodes for replication.
                target_nodes = active_nodes[:self.replication_factor]

                for node_id in target_nodes:
                    success = self.datanodes[node_id].store_block(
                        block_id, chunk
                    )
                    if success:
                        self.block_routing_table[block_id].append(node_id)

            # Commit file metadata after processing all blocks.
            self.file_namespace[filename] = block_ids
            print(
                f"[NameNode METADATA SECURED] File '{filename}' "
                "mapping committed successfully."
            )
            return True

    def run_cluster_health_check(self):
        """Detect under-replicated blocks and simulate re-replication."""
        with self.lock:
            print(
                "\n[NameNode MONITOR] Initiating cluster heartbeat "
                "verification run..."
            )

            for block_id, mapped_nodes in self.block_routing_table.items():
                alive_replicas = [
                    node_id
                    for node_id in mapped_nodes
                    if self.datanodes[node_id].is_alive
                ]

                if len(alive_replicas) >= self.replication_factor:
                    continue

                print(
                    f" -> [ALARM] Block '{block_id}' is under-replicated! "
                    f"(Found: {len(alive_replicas)}/"
                    f"{self.replication_factor})"
                )

                # Find a healthy node that does not already hold this block.
                healthy_nodes = [
                    node_id
                    for node_id, node in self.datanodes.items()
                    if node.is_alive and node_id not in alive_replicas
                ]

                if not healthy_nodes or not alive_replicas:
                    print(
                        f" -> [RECOVERY FAILED] No available source or "
                        f"target for block '{block_id}'."
                    )
                    continue

                target_node = healthy_nodes[0]
                source_node = alive_replicas[0]

                with self.datanodes[source_node].lock:
                    recovered_chunk = (
                        self.datanodes[source_node].storage_disk[block_id]
                    )

                success = self.datanodes[target_node].store_block(
                    block_id, recovered_chunk
                )

                if success:
                    if target_node not in mapped_nodes:
                        mapped_nodes.append(target_node)
                    print(
                        f" -> [HEALED] Re-replicated block '{block_id}' "
                        f"onto DataNode-{target_node}"
                    )


def main():
    print("=" * 58)
    print("Distributed Systems Lab: Virtual HDFS Node Cluster Engine")
    print("=" * 58)

    # 1. Initialize three virtual DataNodes.
    cluster_datanodes = {
        101: VirtualDataNode(node_id=101),
        102: VirtualDataNode(node_id=102),
        103: VirtualDataNode(node_id=103),
    }

    # 2. Configure the master NameNode.
    namenode = VirtualNameNode(
        datanodes=cluster_datanodes,
        replication_factor=2,
    )
    print(
        "[CLUSTER INITIALIZED] 1 NameNode and 3 DataNodes "
        "(101, 102, 103) online."
    )

    # 3. Upload a sample log payload.
    hdfs_file_payload = (
        "LOGS_STREAM_ALPHA:DataPayloadBlockA_"
        "DataPayloadBlockB_DataPayloadBlockC"
    )
    namenode.upload_file("system_diagnostics.log", hdfs_file_payload)

    print(
        f"\n[Initial NameNode Metadata Table Mapping]: "
        f"{namenode.file_namespace}"
    )
    print(
        f"[Initial Block Routing Nodes Distribution]: "
        f"{namenode.block_routing_table}"
    )

    # 4. Simulate a hardware failure.
    print("\n" + "=" * 58)
    print("[HARDWARE FAILURE SIMULATION] DataNode-101 crashes.")
    print("=" * 58)
    cluster_datanodes[101].is_alive = False

    # 5. Run the health check and recovery process.
    time.sleep(0.5)
    namenode.run_cluster_health_check()

    print("\n" + "-" * 58)
    print("Final Adjusted Cluster State Data:")
    print(
        f"Adjusted Block Routing Distribution Table: "
        f"{namenode.block_routing_table}"
    )
    print(
        f"DataNode-102 Remaining Block Indexes: "
        f"{cluster_datanodes[102].get_block_report()}"
    )
    print(
        f"DataNode-103 Remaining Block Indexes: "
        f"{cluster_datanodes[103].get_block_report()}"
    )
    print("-" * 58)
    print("\nTearing down HDFS simulation environment.")


if __name__ == "__main__":
    main()
