import json
import time
import socket
from collections import defaultdict
from utils import log_alert

def detect_attacks(packet_file="packets.json"):
    port_scan_tracker = defaultdict(set)
    syn_counter = defaultdict(int)
    icmp_counter = defaultdict(int)

    print("[*] Starting detection engine... (Press Ctrl+C to stop)")

    with open(packet_file, "r") as f:
        for line in f:
            pkt = json.loads(line)
            raw_data = bytes.fromhex(pkt["raw_data"])

            eth_proto = int.from_bytes(raw_data[12:14], 'big')
            if eth_proto != 0x0800:  # Skip non-IP
                continue

            ip_proto = raw_data[23]
            src_ip = socket.inet_ntoa(raw_data[26:30])
            dst_ip = socket.inet_ntoa(raw_data[30:34])

            # TCP
            if ip_proto == 6:
                dst_port = int.from_bytes(raw_data[36:38], 'big')
                flags = raw_data[47]
                if flags == 0x02:  # SYN flag
                    syn_counter[src_ip] += 1
                    if syn_counter[src_ip] > 100:
                        log_alert("TCP SYN Flood", src_ip, f"{syn_counter[src_ip]} SYN packets")

                port_scan_tracker[src_ip].add(dst_port)
                if len(port_scan_tracker[src_ip]) > 20:
                    log_alert("Port Scan", src_ip, f"{len(port_scan_tracker[src_ip])} ports")

            # ICMP
            elif ip_proto == 1:
                icmp_counter[src_ip] += 1
                if icmp_counter[src_ip] > 50:
                    log_alert("ICMP Flood", src_ip, f"{icmp_counter[src_ip]} ICMP packets")

if __name__ == "__main__":
    detect_attacks()
