import uuid
import sys
class SimulatedHDFSCluster:
    def __init__(self):
        # Maps virtual file paths to their internal metadata properties
        self.namenode_namespace = {}
        # Simulated DataNodes holding block storage data
        self.datanodes = {"DataNode_1": {}, "DataNode_2": {}, "DataNode_3": {}}
        self.default_replication = 2
    def execute_shell_command(self, command_string):
        """Parses and executes simulated HDFS shell operations."""
        tokens = command_string.strip().split()
        if not tokens:
            return
        # Verify hdfs wrapper format
        if tokens[0] != "hdfs" or tokens[1] != "dfs":
            print("Syntax Error: Commands must begin with 'hdfs dfs'")
            return
        action = tokens[2]
        if action == "-put":
            # Syntax: hdfs dfs -put <local_data_text> <hdfs_target_path>
            if len(tokens) < 5:
                print("Error: -put requires [local_data] and [hdfs_target_path]")
                return
            data_payload = tokens[3]
            hdfs_path = tokens[4]
            self._shell_put(data_payload, hdfs_path)
        elif action == "-get":
            # Syntax: hdfs dfs -get <hdfs_source_path>
            if len(tokens) < 4:
                print("Error: -get requires [hdfs_source_path]")
                return
            hdfs_path = tokens[3]
            self._shell_get(hdfs_path)
        elif action == "-setrep":
            # Syntax: hdfs dfs -setrep <replication_factor> <hdfs_target_path>
            if len(tokens) < 5:
                print("Error: -setrep requires [factor_integer] and [hdfs_target_path]")
                return
            factor = int(tokens[3])
            hdfs_path = tokens[4]
            self._shell_setrep(factor, hdfs_path)
        elif action == "-ls":
            self._shell_ls()
        elif action == "-fsck":
            # Special admin diagnostic tool command: hdfs fsck /
            self._admin_fsck()
        else:
            print(f"Unknown HDFS Shell action: {action}")
    def _shell_put(self, data, path):
        if path in self.namenode_namespace:
            print(f"Error: Path '{path}' already exists in the HDFS namespace.")
            return
        # Split text into distinct data blocks
        chunks = [data[i:i+4] for i in range(0, len(data), 4)]
        file_blocks = []
        print(f"[HDFS Shell -put] Staging ingestion for file: '{path}'...")
        for chunk in chunks:
            block_id = f"blk_{uuid.uuid4().hex[:6]}"
            file_blocks.append(block_id)
            # Replicate block to match current default cluster configurations
            nodes = list(self.datanodes.keys())[:self.default_replication]
            for node in nodes:
                self.datanodes[node][block_id] = chunk
                print(f" -> Allocated Block {block_id} onto {node} storage layer.")
        # Commit file transaction metadata table to NameNode
        self.namenode_namespace[path] = {
            "blocks": file_blocks,
            "replication_factor": self.default_replication,
            "size_chars": len(data)
        }
        print("Command execution complete. File successfully committed to NameNode database.\n")
    def _shell_get(self, path):
        print(f"[HDFS Shell -get] Streaming and reassembling blocks for file: '{path}'...")
        if path not in self.namenode_namespace:
            print(f"Error: File '{path}' not found in HDFS metadata directory maps.\n")
            return
        metadata = self.namenode_namespace[path]
        reconstructed_string = ""
        # Pull blocks back sequentially from available live node locations
        for block_id in metadata["blocks"]:
            block_found = False
            for node_id, storage in self.datanodes.items():
                if block_id in storage:
                    reconstructed_string += storage[block_id]
                    block_found = True
                    break
            if not block_found:
                reconstructed_string += "[CORRUPT_BLOCK_MISSING]"
        print(f" -> Reassembled Standard File Output Payload:\n\"{reconstructed_string}\"\n")
    def _shell_setrep(self, new_factor, path):
        if path not in self.namenode_namespace:
            print(f"Error: Path '{path}' does not exist.\n")
            return
        if new_factor > len(self.datanodes) or new_factor <= 0:
            print(f"Error: Invalid factor. Available DataNodes: 1-{len(self.datanodes)}\n")
            return
        metadata = self.namenode_namespace[path]
        old_factor = metadata["replication_factor"]
        metadata["replication_factor"] = new_factor
        print(f"[HDFS Shell -setrep] Altering replication factor for '{path}' ({old_factor} -> {new_factor})...")
        for block_id in metadata["blocks"]:
            # Count active block configurations
            current_replicas = [node for node, disk in self.datanodes.items() if block_id in disk]
            if len(current_replicas) < new_factor:
                # Up-replication required: copy to an empty node
                needed = new_factor - len(current_replicas)
                available_targets = [n for n in self.datanodes.keys() if n not in current_replicas]
                # Recover chunk content from the first available replica
                chunk_data = self.datanodes[current_replicas[0]][block_id]
                for i in range(min(needed, len(available_targets))):
                    target = available_targets[i]
                    self.datanodes[target][block_id] = chunk_data
                    print(f" -> [UP-REPLICATE] Cloned block {block_id} onto {target}")
            elif len(current_replicas) > new_factor:
                # Down-replication required: purge excess blocks
                excess = len(current_replicas) - new_factor
                for i in range(excess):
                    target_to_purge = current_replicas[i]
                    del self.datanodes[target_to_purge][block_id]
                    print(f" -> [DOWN-REPLICATE] Purged excess block {block_id} from {target_to_purge}")
        print("Replication changes successfully updated across the cluster.\n")
    def _shell_ls(self):
        print("\n[HDFS Shell -ls] Found entries matching filesystem root structure:")
        print(f"{'Permissions':<12} {'Replication':<12} {'File Size':<10} {'HDFS File Path':<20}")
        print("-" * 60)
        for path, meta in self.namenode_namespace.items():
            print(f"rw-r--r--    {meta['replication_factor']:<12} {meta['size_chars']:<10} {path:<20}")
        print("")
    def _admin_fsck(self):
        print("\n==========================================================")
        print("Hadoop File System Check Utility Execution Run: fsck /")
        print("==========================================================")
        total_files = len(self.namenode_namespace)
        total_blocks = 0
        under_replicated = 0
        corrupt_blocks = 0
        for path, meta in self.namenode_namespace.items():
            target_rep = meta["replication_factor"]
            for block_id in meta["blocks"]:
                total_blocks += 1
                # Check real physical data presence on nodes
                actual_count = sum(1 for node, disk in self.datanodes.items() if block_id in disk)
                if actual_count == 0:
                    corrupt_blocks += 1
                elif actual_count < target_rep:
                    under_replicated += 1
        print(f"Total Status: {'HEALTHY' if corrupt_blocks == 0 else 'CORRUPT / DEGRADED'}")
        print(f" Total files tracked: {total_files}")
        print(f" Total blocks analyzed: {total_blocks}")
        print(f" Under-replicated blocks count: {under_replicated}")
        print(f" Corrupt blocks count: {corrupt_blocks}")
        print("==========================================================\n")
def run_interactive_lab():
    cluster = SimulatedHDFSCluster()
    print("==========================================================")
    print("Distributed Systems Lab: HDFS Shell & fsck Tracker Engine")
    print("==========================================================\n")
    print("Pre-loading cluster with base files. Type 'exit' to quit.\n")
    # Pre-load data file asset items
    cluster.execute_shell_command("hdfs dfs -put DataStreamPayload_01 /user/hadoop/logs.txt")
    # Main interactive shell loop execution path
    while True:
        try:
            cmd = input("hdfs_shell_user@localhost$ ")
            if cmd.strip().lower() == "exit":
                print("Closing down shell session interface link.")
                break
            if cmd.strip():
                cluster.execute_shell_command(cmd)
        except KeyboardInterrupt:
            print("\nTerminated session.")
            break
        except Exception as e:
            print(f"Command Error: {e}\n")
if __name__ == "__main__":
    run_interactive_lab()