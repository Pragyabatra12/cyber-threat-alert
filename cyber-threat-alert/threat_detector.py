import re
import json
from vt_api import check_ip, check_hash
from email_alert import send_alert

# Load config
with open("config.json") as f:
    config = json.load(f)

API_KEY = config["vt_api_key"]
THRESHOLD = config.get("alert_threshold", 1)

# Read logs
with open("logs/sample_logs.txt") as f:
    log_lines = f.readlines()

# Patterns
ip_pattern = r"(?:\d{1,3}\.){3}\d{1,3}"
hash_pattern = r"[a-fA-F0-9]{32,64}"

for line in log_lines:
    # Check for IPs
    ips = re.findall(ip_pattern, line)
    for ip in ips:
        print(f"Checking IP: {ip}")
        score = check_ip(ip, API_KEY)
        if score is not None:
            if score >= THRESHOLD:
                send_alert(f"Malicious IP detected: {ip} (VT score: {score})")
            else:
                print(f"→ IP {ip} is clean (score: {score})")
        else:
            print("Error checking IP.")

    # Check for file hashes
    hashes = re.findall(hash_pattern, line)
    for h in hashes:
        print(f"Checking file hash: {h}")
        score = check_hash(h, API_KEY)
        if score is not None:
            if score >= THRESHOLD:
                send_alert(f"Malicious file hash detected: {h} (VT score: {score})")
            else:
                print(f"→ Hash {h} is clean (score: {score})")
        else:
            print("Error checking hash.")
