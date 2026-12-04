import socket
import subprocess
import urllib.request
from datetime import datetime

# List of authorized targets to check (use localhost or safe test domains)
TARGETS = ["127.0.0.1", "scanme.nmap.org"]
COMMON_PORTS = [21, 22, 80, 443, 3306, 8080]

def check_ports(target):
    open_ports = []
    for port in COMMON_PORTS:
        # Create a TCP socket to test if the port is open
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1.0)
        result = sock.connect_ex((target, port))
        if result == 0:
            open_ports.append(port)
        sock.close()
    return open_ports

def check_web_status(target):
    url = f"http://{target}"
    try:
        response = urllib.request.urlopen(url, timeout=3)
        return f"Online (HTTP {response.status})"
    except Exception:
        return "No active HTTP service detected"

def generate_advisory(open_ports):
    advice = []
    if 21 in open_ports:
        advice.append("- [HIGH RISK] Port 21 (FTP) is open: Unencrypted file transfer exposed. Replace with SFTP.")
    if 22 in open_ports:
        advice.append("- [MEDIUM RISK] Port 22 (SSH) is open: Restrict access to trusted IP addresses via firewall.")
    if 3306 in open_ports:
        advice.append("- [CRITICAL RISK] Port 3306 (MySQL) is exposed: Databases should never be publicly accessible.")
    if 8080 in open_ports:
        advice.append("- [MEDIUM RISK] Port 8080 is open: Verify no unauthenticated admin dashboards are exposed.")
    if not advice:
        advice.append("- [LOW RISK] No high-risk administrative or database ports detected.")
    return "\n".join(advice)

def main():
    report_lines = []
    header = f"=== ATTACK SURFACE & THREAT ADVISORY REPORT ===\nGenerated: {datetime.now()}\n"
    print(header)
    report_lines.append(header)

    for target in TARGETS:
        print(f"Scanning target: {target}...")
        open_ports = check_ports(target)
        web_status = check_web_status(target)
        advisory = generate_advisory(open_ports)

        section = (
            f"Target: {target}\n"
            f"Web Status: {web_status}\n"
            f"Open Ports: {open_ports if open_ports else 'None detected'}\n"
            f"Threat Advisory & Remediation:\n{advisory}\n"
            f"{'-'*50}\n"
        )
        print(section)
        report_lines.append(section)

    # Save report to a file
    with open("sample_advisory_report.txt", "w") as f:
        f.writelines(report_lines)
    print("Report saved to sample_advisory_report.txt")

if __name__ == "__main__":
    main()
