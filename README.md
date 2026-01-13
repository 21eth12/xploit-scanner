# Xploit-Scanner (fast Nmap Automator)

## Description
A Python-based automated network auditor. This tool wraps the powerful Nmap engine to perform service version detection and OS fingerprinting, then parses the results to provide **defensive security recommendations**.

## ⚡ Features
- **Automated Scanning:** Runs Nmap with `-sV` (Version) and `-O` (OS Detection).
- **Intelligent Parsing:** Extracts open ports and service banners using Regex.
- **Defensive Context:** Automatically suggests hardening steps for common services like SSH, SMB, and HTTP.

## 🛠️ Usage
**Note:** This tool requires `nmap` installed on the system (Pre-installed on Kali).


Run with `sudo` for OS detection to work:
This is for eductional purposes only 
```bash
sudo python3 Xploit.py <target_ip>
