# 🛡️ Threat Detection and Alerting System

## Overview
This is a simple Python project that mimics how a basic threat detection engine works in a real-world SOC (Security Operations Center). It reads system or application logs, extracts potential indicators of compromise (IOCs) like IP addresses and file hashes, checks them against VirusTotal's threat intelligence API, and sends alerts when known threats are found.

It's built to be lightweight, easy to understand, and perfect for anyone starting out in cybersecurity.

## Key Features
- 📄 Parses logs for suspicious IPs and file hashes
- 🌐 Integrates with VirusTotal to verify threats
- 🔔 Sends out alerts if malicious activity is detected
- 🛠️ Easy to configure and extend

## Folder Structure
```
cyber-threat-alert/
├── logs/
│   └── sample_logs.txt           # Sample log file with fake entries
├── threat_detector.py            # Main script that ties everything together
├── vt_api.py                     # Handles communication with VirusTotal API
├── email_alert.py                # Optional: sends alerts via email
├── config.json                   # Configuration file (e.g., VT API key)
├── requirements.txt              # Python package dependencies
└── README.md                     # This file
```

## How to Use It
1. 🗝️ Get your free [VirusTotal API key](https://www.virustotal.com/gui/join-us).
2. 🔧 Open `config.json` and paste your API key where it says `"YOUR_API_KEY"`.
3. 📦 Install dependencies:
```bash
pip install -r requirements.txt
```
4. ▶️ Run the main script:
```bash
python3 threat_detector.py
```

## Output
If the tool finds any known malicious IPs or file hashes in the log, it will:
- Print an alert to the console
- (Optional) Send you an email notification

## Why This Project?
If you're new to cybersecurity or preparing for an interview, this project helps you understand:
- How real-time detection works in a SIEM
- The basics of log analysis
- How to automate threat intelligence with public APIs
- How alerts are triggered based on suspicious activity

## Future Ideas
- Integrate with Slack or Discord instead of email
- Support real-time log monitoring
- Build a simple dashboard to view alerts

---

Created for learning, practice, and portfolio-building 💻🔒
