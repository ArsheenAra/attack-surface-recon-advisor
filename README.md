# Automated Attack Surface & Threat Advisory Tool

A lightweight Python-based reconnaissance and security reporting utility built on Linux. This tool automates external port enumeration, verifies HTTP service availability, and translates raw technical findings into plain-English threat advisories with actionable remediation steps.

---

## Project Structure

```text
attack-surface-recon-advisor/
├── recon_advisor.py              # Main Python reconnaissance & advisory script
├── sample_advisory_report.txt    # Auto-generated client-ready threat report
└── README.md                     # Project documentation
```

---

## Problem Statement

Organizations frequently lose visibility over internet-facing assets, leading to the accidental exposure of administrative ports (SSH, FTP) or databases (MySQL). In addition, raw network scan outputs are often too technical for non-technical stakeholders to prioritize quickly.

## Solution & Key Features

* **Automated TCP Port Enumeration:** Scans authorized target hosts across high-value service ports (`21, 22, 80, 443, 3306, 8080`) using Python's `socket` module.
* **HTTP Endpoint Verification:** Checks active web services and records HTTP response status codes (`200 OK`, unreachable, etc.).
* **Risk-Prioritized Threat Advisory:** Classifies exposed ports by severity and pairs them with business impact explanations and firewall remediation steps.
* **Automated Report Export:** Outputs a timestamped, readable summary report (`sample_advisory_report.txt`) suitable for security teams and clients.

---

## Risk Classification Matrix

| Port | Service | Assigned Severity | Remediation Guidance |
| :--- | :--- | :--- | :--- |
| **3306** | MySQL Database | **CRITICAL** | Block public access immediately; restrict to internal subnets. |
| **21** | FTP | **HIGH** | Disable unencrypted FTP and migrate to SFTP/SSH. |
| **22** | SSH | **MEDIUM** | Restrict access to trusted admin IPs via firewall rules. |
| **8080** | Alt HTTP / Admin | **MEDIUM** | Ensure no unauthenticated dashboards are publicly exposed. |
| **80 / 443** | HTTP / HTTPS | **LOW / INFO** | Verify valid TLS certificates and HTTP-to-HTTPS redirection. |

---

## Tech Stack

* **Language:** Python 3 (`socket`, `urllib.request`, `datetime`)
* **Operating System:** Linux (Ubuntu / Kali CLI)
* **Core Concepts:** TCP/IP Networking, Attack Surface Monitoring, Vulnerability Remediation Advisory

---

## Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd attack-surface-recon-advisor
   ```

2. **Run the scanner:**
   ```bash
   python3 recon_advisor.py
   ```

---

## Sample Output

```text
=== ATTACK SURFACE & THREAT ADVISORY REPORT ===
Generated: 2026-12-04 17:25:10

Target: scanme.nmap.org
Web Status: Online (HTTP 200)
Open Ports: [22, 80]
Threat Advisory & Remediation:
- [MEDIUM RISK] Port 22 (SSH) is open: Restrict access to trusted IP addresses via firewall.
--------------------------------------------------
```

---

## Future Roadmap

* Add multi-threading (`concurrent.futures`) to speed up scanning across multiple targets.
* Integrate DNS subdomain discovery and SSL/TLS certificate expiration checks.
* Add JSON export support for integration with SIEM and ticketing dashboards.

---

## Disclaimer

This tool was built strictly for educational purposes and authorized security assessments. Only run scans against systems you own or have explicit written permission to test.
