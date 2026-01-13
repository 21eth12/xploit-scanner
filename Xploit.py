import subprocess
import re
import sys
from typing import Dict, List, Tuple

# --- Configuration for Ethical Auditing ---
NMAP_PATH = "/usr/bin/nmap"  # Default Kali path

def check_dependencies():
    """Checks if Nmap is installed and accessible."""
    try:
        subprocess.run([NMAP_PATH, "-h"], capture_output=True, check=True)
    except FileNotFoundError:
        print(f"\n[CRITICAL ERROR] Nmap not found at {NMAP_PATH}. Please ensure Nmap is installed.")
        sys.exit(1)
    except subprocess.CalledProcessError:
        pass

def run_nmap_scan(target_ip: str) -> str:
    print(f"\n[+] Expert Audit Initiated: Scanning {target_ip}...")
    # -sV: Version detection, -O: OS detection, -T4: Aggressive timing
    nmap_command = [NMAP_PATH, "-sV", "-O", "-T4", target_ip]
    
    try:
        process = subprocess.run(
            nmap_command,
            capture_output=True,
            text=True,
            timeout=180,
            check=True
        )
        return process.stdout
    except subprocess.CalledProcessError as e:
        print(f"[-] Nmap Scan Failed. Did you run with sudo? Error: {e.stderr.strip()}")
        return ""
    except subprocess.TimeoutExpired:
        print(f"[-] Nmap Scan Timed Out.")
        return ""

def parse_nmap_output(raw_output: str) -> Tuple[List[Dict[str, str]], str]:
    open_services = []
    os_guess = "N/A"
    
    port_pattern = re.compile(r"(\d+)/tcp\s+open\s+(\w+)\s+(.+)")
    os_pattern = re.compile(r"OS details: (.*)")

    for line in raw_output.splitlines():
        match_port = port_pattern.search(line)
        if match_port:
            port, service, version = match_port.groups()
            open_services.append({
                "port": port,
                "service": service.upper(),
                "version": version.strip()
            })
            
        match_os = os_pattern.search(line)
        if match_os:
            os_guess = match_os.group(1).strip()
            
    return open_services, os_guess

def provide_defensive_analysis(services: List[Dict[str, str]], os_guess: str):
    print("\n" + "="*80)
    print("|| 🛡 Defensive Security Audit and Vulnerability Matching ||")
    print("="*80)
    print(f"[OS Guess]: {os_guess}\n")

    if not services:
        print("[AUDIT RESULT] No common open ports found.")
        return

    for service in services:
        port = service['port']
        name = service['service']
        version = service['version']
        
        vulnerability_search_term = f"'{name} {version}' vulnerability CVE"
        recommendations = [
            "Check for CVEs matching this version.",
            "Ensure least privilege.",
            "Review firewall rules."
        ]

        # Specific Logic
        if name == "MSRPC":
            recommendations.append("Block at perimeter; critical Windows RPC service.")
        elif "HTTP" in name:
            recommendations.append("Check for web server vulnerabilities (LFI/RCE/SQLi).")
        elif name == "SSH":
            recommendations.append("Disable root login; use key-based auth.")
        elif name == "FTP":
            recommendations.append("Consider migrating to SFTP; FTP is unencrypted.")
        elif "SMB" in name:
            recommendations.append("Ensure SMBv1 is disabled to prevent EternalBlue-type exploits.")
        
        print(f"\n[PORT {port} / {name}] Version: {version}")
        print(f"    [SEARCH QUERY]: {vulnerability_search_term}")
        print("    [HARDENING]:")
        for rec in recommendations:
            print(f"      - {rec}")
            
    print("\n" + "="*80)
    print("Audit complete.")
    print("="*80)

def main():
    print("="*60)
    print("Rivals Python Network Security Auditor (X couldhackyou hehe)")
    print("Ethical Audit Tool: Xploit.py")
    print("="*60)
    
    check_dependencies()

    if len(sys.argv) != 2:
        print(f"Usage: sudo python3 {sys.argv[0]} <target_ip>")
        sys.exit(1)
        
    target_ip = sys.argv[1]
    raw_output = run_nmap_scan(target_ip)
    
    if raw_output:
        open_services, os_guess = parse_nmap_output(raw_output)
        provide_defensive_analysis(open_services, os_guess)

if __name__ == "__main__":
    main()
