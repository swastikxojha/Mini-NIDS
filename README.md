Mini Network Intrusion Detection System (NIDS)

A lightweight Network Intrusion Detection System built using Python and Flask that captures, analyzes, and detects suspicious network activity such as Port Scans, TCP SYN Floods, and ICMP Floods.
It uses raw sockets on Linux for low-level packet capture and a Flask web dashboard for real-time alert visualization.

FEATURES

Packet Capture: Uses raw sockets to sniff Ethernet frames directly from the network interface.

Detection Engine: Identifies Port Scans, TCP SYN Floods, and ICMP Floods using signature-based thresholds.

Alert Logging: Stores all detections in structured JSON logs for later analysis.

Web Dashboard: Flask-based interface to monitor alerts in real time.

Modular Design: Separate modules for capture, detection, utilities, and alert visualization.

TECH STACK

Programming Language: Python 3
Web Framework: Flask
Networking: Raw Sockets (AF_PACKET, SOCK_RAW)
Storage: JSON log files
Visualization: HTML + TailwindCSS (Flask Template)
Operating System: Linux (for AF_PACKET support)

PROJECT STRUCTURE

mini_nids/
│
├── packet_capture.py -> Captures raw packets
├── detection_engine.py -> Detects anomalies (Port scan, SYN flood, ICMP flood)
├── alerts_app.py -> Flask web dashboard for alerts
├── utils.py -> Helper functions for logging and formatting
└── alerts.json -> Generated alert log file

INSTALLATION & SETUP

Clone the repository:
git clone https://github.com/
<your-username>/mini-nids.git
cd mini-nids

Install dependencies:
pip install flask

Run the NIDS:

Step 1: Capture packets (root required)
sudo python3 packet_capture.py

Step 2: Analyze captured packets
python3 detection_engine.py

Step 3: Launch the Flask Dashboard
python3 alerts_app.py

Then open http://localhost:5000
 to view live alerts.

HOW IT WORKS

Packet Capture:
The system uses Linux raw sockets (AF_PACKET, SOCK_RAW) to read Ethernet frames directly from the network card.

Detection Logic:
The detection engine parses packets and monitors activity:

Port Scan: Many destination ports accessed by the same source IP.

TCP SYN Flood: Excessive SYN packets without corresponding ACKs.

ICMP Flood: High rate of ICMP echo requests (pings).

Alert Logging & Visualization:
Detected threats are saved in alerts.json and visualized on a Flask web dashboard.
