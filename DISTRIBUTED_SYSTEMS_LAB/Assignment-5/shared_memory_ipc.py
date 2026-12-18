import threading
import time
import random
class SimulatedSharedMemory:
    def __init__(self):
        self.memory_buffer ={
            "transaction_count": 0,
            "system_status": "Operational",
            "shared_log": []
        }

        self.memory_lock = threading.Lock()
    def write_data(self, process_name,key,value):
        """Simulates a process attempting to write data to shared memory."""
        print(f"{process_name} attempting to gain exclusive WRITE lock...")
        with self.memory_lock:
            print(
                f"->[{process_name}] Lock acquired!"
                "Accessing critical section..."
            )
            # Simulate processing delay within the critical section
            time.sleep(random.uniform(0.1, 0.4))
            # Update the shared state variables
            self.memory_buffer[key] = value
            self.memory_buffer["transaction_count"] += 1
            self.memory_buffer["shared_log"].append(
                f"{process_name} modified {key}"
            )
            print(
                f" -> [{process_name}] Write completed. "
                "Releasing lock."
            )
        # Lock is automatically released here
        # because of the 'with' context
    def read_data(self, process_name, key):
        """Simulates a process attempting to read data from shared memory."""
        print(f"[{process_name}] Attempting to gain exclusive READ lock...")
        with self.memory_lock:
            print(
                f" -> [{process_name}] Lock acquired! "
                "Reading shared memory state..."
            )
            time.sleep(0.1)

            data_value = self.memory_buffer.get(key, None)
            current_tx = self.memory_buffer["transaction_count"]
            print(
                f" -> [{process_name}] Read Data [{key}]: "
                f"{data_value} (Global TX: {current_tx})"
            )
            return data_value
def virtual_writer_process(process_id, shared_mem):
    """Target routine simulating an autonomous writer process."""
    process_name = f"Process-Writer-{process_id}"
    metrics = ["METRIC_A", "METRIC_B", "METRIC_C"]
    for _ in range(2):
        chosen_metric = random.choice(metrics)
        simulated_value = random.randint(100, 999)
        # Execute the write operation on the shared space
        shared_mem.write_data(
            process_name,
            chosen_metric,
            simulated_value
        )
        # Sleep to simulate local computation
        # before the next memory request
        time.sleep(random.uniform(0.5, 1.0))
def virtual_reader_process(process_id, shared_mem):
    """Target routine simulating an autonomous reader process."""
    process_name = f"Process-Reader-{process_id}"
    for _ in range(2):
        # Execute the read operation on the shared space
        shared_mem.read_data(
            process_name,
            "transaction_count"        )
        time.sleep(random.uniform(0.4, 0.8))
def main():
    print(
        "--- Initializing Shared Memory IPC Simulation Environment ---"
    )
    # Instantiate the unified shared memory object instance
    shared_memory_space = SimulatedSharedMemory()
    # Spin up concurrent virtual processes (represented by threads)
    processes = []

    # Create 2 Writer processes and 2 Reader processes
    for i in range(1, 3):
        writer = threading.Thread(
            target=virtual_writer_process,
            args=(i, shared_memory_space)
        )

        reader = threading.Thread(
            target=virtual_reader_process,
            args=(i, shared_memory_space)
        )

        processes.extend([writer, reader])

    # Start execution of all processes simultaneously
    for p in processes:
        p.start()

    # Wait for all processes to finish their memory tasks
    for p in processes:
        p.join()

    print("\n--- Final Simulated Shared Memory State Dump ---")

    print(
        f"Buffer Contents: "
        f"{shared_memory_space.memory_buffer}"
    )
    print(
        f"Shared Log History: "
        f"{shared_memory_space.memory_buffer['shared_log']}"
    )
    print("\nTearing down IPC simulation environment.")
if __name__ == "__main__":
    main()