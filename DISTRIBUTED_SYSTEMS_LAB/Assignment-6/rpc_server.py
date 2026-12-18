from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler
# Restrict the server to handle requests only on a specific loopback path
class RequestHandler(SimpleXMLRPCRequestHandler):
    rpc_paths = ("/RPC2",)
def run_rpc_server():
    LOOPBACK_IP = "127.0.0.1"
    PORT = 8500
    # Initialize the XML-RPC Server container
    with SimpleXMLRPCServer(
        (LOOPBACK_IP, PORT),
        requestHandler=RequestHandler,
        allow_none=True
    ) as server:
        server.register_introspection_functions()

        print(
            f"[RPC SERVER ACTIVE] Registering procedures at "
            f"http://{LOOPBACK_IP}:{PORT}/RPC2"
        )
        # --- Procedure Definitions ---
        def calculate_factorial(n):
            """
            Procedure 1: Computes the factorial of a given integer.
            """
            print(
                f"[SERVER LOG] Client invoked "
                f"'calculate_factorial' with arg: {n}"
            )
            if n < 0:
                return "Error: Negative integer provided."
            result = 1
            for i in range(1, n + 1):
                result *= i
            return result
        def check_node_health(node_status_map):
            """ Procedure 2: Parses a distributed dictionary structure and returns status checks. """
            print(
                "[SERVER LOG] Client invoked "
                "'check_node_health' with system dict state."
            )

            offline_nodes = []

            for node, status in node_status_map.items():
                if status.upper() == "OFFLINE":
                    offline_nodes.append(node)


            return {
                "active_alert": len(offline_nodes) > 0,
                "offline_count": len(offline_nodes),
                "flagged_nodes": offline_nodes
            }

        # --- Register Functions to the RPC Service Space ---

        server.register_function(
            calculate_factorial,
            "compute.factorial"
        )
        server.register_function(
            check_node_health,
            "system.health_check"
        )
        print(
            "[RPC SERVER LOG] Procedures registered successfully. "
            "Awaiting remote invocations..."
        )
        # Start the execution engine
        server.serve_forever()
if __name__ == "__main__":
    run_rpc_server()