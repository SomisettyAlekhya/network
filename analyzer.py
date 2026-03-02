# analyzer.py

from detector import detect_threat
import time

def analyze_traffic(traffic_data):
    total_bytes = traffic_data["bytes_sent"] + traffic_data["bytes_recv"]

    packet_data = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "bytes_sent": traffic_data["bytes_sent"],
        "bytes_recv": traffic_data["bytes_recv"],
        "total_bytes": total_bytes
    }

    detect_threat(packet_data)