# detector.py

import csv
import os

LOG_FILE = "logs.csv"

# Create CSV file if not exists
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "timestamp",
            "bytes_sent",
            "bytes_recv",
            "total_bytes",
            "status"
        ])

def detect_threat(packet_data):
    status = "Normal"

    # Simple anomaly rule
    if packet_data["total_bytes"] > 500000:  # 500 KB spike
        status = "Suspicious"

    log_data(packet_data, status)

def log_data(packet_data, status):
    with open(LOG_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            packet_data["timestamp"],
            packet_data["bytes_sent"],
            packet_data["bytes_recv"],
            packet_data["total_bytes"],
            status
        ])