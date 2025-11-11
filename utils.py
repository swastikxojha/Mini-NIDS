import json
import time
import os

ALERT_FILE = "alerts.json"

def current_time():
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())

def log_alert(alert_type, src_ip, details=""):
    alert = {
        "timestamp": current_time(),
        "type": alert_type,
        "source_ip": src_ip,
        "details": details
    }

    os.makedirs(os.path.dirname(ALERT_FILE), exist_ok=True) if "/" in ALERT_FILE else None
    with open(ALERT_FILE, "a") as f:
        f.write(json.dumps(alert) + "\n")

    print(f"\033[91m[ALERT]\033[0m {alert_type} from {src_ip} → {details}")
