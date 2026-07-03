from collections import Counter

log_file = "logs/sample.log"

failed_ips = []

with open(log_file, "r") as file:
    for line in file:
        parts = line.strip().split()

        event = parts[2]
        ip = parts[3]

        if event == "LOGIN_FAILED":
            failed_ips.append(ip)

ip_counts = Counter(failed_ips)

print("\n=== Security Report ===\n")

for ip, count in ip_counts.items():
    print(f"{ip}: {count} failed attempts")

print("\nPotential Threats:")

for ip, count in ip_counts.items():
    if count >= 3:
        print(f"ALERT: {ip} generated {count} failed logins")