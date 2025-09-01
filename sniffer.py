from scapy.all import sniff, IP, TCP, UDP
import csv

with open("packets.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Protocol", "Source", "Destination", "Alert"])

    def packet_callback(packet):
        if IP in packet:
            ip_src = packet[IP].src
            ip_dst = packet[IP].dst
            proto = "OTHER"
            alert = ""

            if TCP in packet:
                proto = "TCP"
                if packet[TCP].dport == 23:  # suspicious port
                    alert = "⚠️ Telnet suspicious traffic"
            elif UDP in packet:
                proto = "UDP"

            print(f"[{proto}] {ip_src} -> {ip_dst} {alert}")
            writer.writerow([proto, ip_src, ip_dst, alert])

    print("Sniffing... Press Ctrl+C to stop.")
    sniff(prn=packet_callback, count=50)
