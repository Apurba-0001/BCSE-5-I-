import json
import xml.etree.ElementTree as ET


class MiddlewareSimulator:
    def __init__(self, data_payload):
        self.payload = data_payload

    def simulate_java_rmi_jrmp(self):
        """Simulates Java RMI payload packaging: Java Native Binary Serialization over TCP."""
        java_metadata_header = b"\xac\xed\x00\x05sr\x00\x1bcom.enterprise.banking.Account"
        raw_binary_data = bytes(str(self.payload), "utf-8")
        serialized_stream = java_metadata_header + raw_binary_data
        protocol_packet_size = len(serialized_stream)
        return "Java RMI (JRMP/Binary)", protocol_packet_size, serialized_stream

    def simulate_net_remoting_binary(self):
        """Simulates .NET Remoting via TCP Channel: .NET BinaryFormatter over raw TCP."""
        net_metadata_header = b"\x00\x01\x00\x00\x00\xff\xff\xff\xff\x01\x00\x00\x00"
        raw_binary_data = bytes(json.dumps(self.payload), "utf-8")
        serialized_stream = net_metadata_header + raw_binary_data
        protocol_packet_size = len(serialized_stream)
        return ".NET Remoting (TCP/Binary)", protocol_packet_size, serialized_stream

    def simulate_net_remoting_soap(self):
        """Simulates .NET Remoting via HTTP Channel: SOAP XML Formatter over HTTP."""
        soap_env = ET.Element(
            "SOAP-ENV:Envelope",
            {
                "xmlns:SOAP-ENV": "http://schemas.xmlsoap.org/soap/envelope/",
                "SOAP-ENV:encodingStyle": "http://schemas.xmlsoap.org/soap/encoding/",
            },
        )

        body = ET.SubElement(soap_env, "SOAP-ENV:Body")
        method = ET.SubElement(
            body,
            "ns1:ExecuteTransaction",
            {"xmlns:ns1": "http://net-remotingservice"},
        )

        for key, val in self.payload.items():
            param = ET.SubElement(method, key)
            param.text = str(val)

        xml_string = ET.tostring(soap_env, encoding="utf-8")
        protocol_packet_size = len(xml_string)
        return ".NET Remoting (HTTP/SOAP)", protocol_packet_size, xml_string


def run_comparison_suite():
    print("=" * 70)
    print("Distributed Systems Lab: Heterogeneous Middleware Parameter Simulator")
    print("=" * 70)
    print()

    banking_payload = {
        "account_id": "ACC-992104",
        "holder_name": "Alexander Montgomery",
        "ledger_balance": 75350.25,
        "routing_code": "RT-00291-X",
    }

    print(f"[Initial Input Payload Data Structure]:\n{banking_payload}\n")
    simulator = MiddlewareSimulator(banking_payload)
    simulations = [
        simulator.simulate_java_rmi_jrmp(),
        simulator.simulate_net_remoting_binary(),
        simulator.simulate_net_remoting_soap(),
    ]

    print("--- Running Network Footprint Parameter Extraction ---\n")
    results_table = []

    for name, packet_size, stream in simulations:
        print(f"[{name}] Completed formatting loop.")
        print(f" -> Total Wire Payload Footprint: {packet_size} bytes")

        if isinstance(stream, bytes) and name.endswith("SOAP)"):
            print(f" -> Wire Sample Data:\n{stream.decode('utf-8')}\n")
        else:
            print(f" -> Wire Sample Data (Binary Bytes Dumped): {stream[:40]}...\n")

        results_table.append((name, packet_size))

    print("--- Final Parameter Analysis Summary Matrix ---")
    print(f"{'Middleware Architecture / Channel':<35} | {'Wire Footprint Size':<20}")
    print("-" * 60)

    for name, size in results_table:
        print(f"{name:<35} | {size:<4} bytes")

    print("-" * 60)


if __name__ == "__main__":
    run_comparison_suite()