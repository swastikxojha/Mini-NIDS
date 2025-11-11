import socket
import json
import time

def capture_packets(output_file="packets.json"):
    conn = socket.socket(socket.AF_PACKET, socket.SOCK_RAW, socket.ntohs(3))
    print("[*] Starting packet capture... (Press Ctrl+C to stop)")

    with open(output_file, "a") as f:
        try:
            while True:
                raw_data, addr = conn.recvfrom(65535)
                packet_info = {
                    "timestamp": time.time(),
                    "raw_data": raw_data.hex()
                }
                f.write(json.dumps(packet_info) + "\n")
        except KeyboardInterrupt:
            print("\n[!] Stopping capture.")
            conn.close()

if __name__ == "__main__":
    capture_packets()
