# Network Packet Sniffer

## 📌 Overview
This project is a simple **Network Packet Sniffer** built using **Python (Scapy)**.  
It captures live network packets, extracts source & destination IPs, protocol type (TCP/UDP/Other),  
and stores them in a CSV file for further analysis.

## ⚙️ Tools & Technologies
- Python 3.11
- Scapy
- Npcap (for Windows packet capture)
- VS Code

## 🚀 How It Works
1. Runs a sniffer using `scapy.sniff()`
2. Extracts IP source, destination, and protocol
3. Logs packet details into **packets.csv**
4. Flags suspicious packets (e.g., Telnet traffic on port 23)

## 📂 Files
- `sniffer.py` → Main Python script
- `packets.csv` → Captured packets log
- `screenshots/` → Proof of execution
- `report.pdf` → Final project report

## 📸 Sample Output
```csv
Protocol,Source,Destination,Alert
TCP,192.168.10.4,13.107.246.48,
UDP,192.168.10.4,142.251.222.110,
OTHER,192.168.10.4,203.74.222.2,
