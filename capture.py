# capture.py

import psutil
import time
from analyzer import analyze_traffic

def monitor_network():
    old_data = psutil.net_io_counters()

    while True:
        time.sleep(2)
        new_data = psutil.net_io_counters()

        bytes_sent = new_data.bytes_sent - old_data.bytes_sent
        bytes_recv = new_data.bytes_recv - old_data.bytes_recv

        traffic_data = {
            "bytes_sent": bytes_sent,
            "bytes_recv": bytes_recv
        }

        analyze_traffic(traffic_data)

        old_data = new_data

if __name__ == "__main__":
    print("Monitoring network traffic (No admin required)...")
    monitor_network()