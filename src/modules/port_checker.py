# Port Checker Module
# I built this while learning about network ports and services
# Checks for open ports on a target host - useful for reconnaissance
# -- Mohamed Solaiman

import socket
import sys
from colorama import Fore
from datetime import datetime


# Common ports and their services - I learned these from studying network fundamentals
COMMON_PORTS = {
    21: 'FTP',
    22: 'SSH',
    23: 'Telnet',
    25: 'SMTP',
    53: 'DNS',
    80: 'HTTP',
    110: 'POP3',
    143: 'IMAP',
    443: 'HTTPS',
    445: 'SMB',
    993: 'IMAPS',
    995: 'POP3S',
    3306: 'MySQL',
    3389: 'RDP',
    5432: 'PostgreSQL',
    5900: 'VNC',
    6379: 'Redis',
    8080: 'HTTP-Proxy',
    8443: 'HTTPS-Alt',
    27017: 'MongoDB',
}


def scan_port(host, port, timeout=1.0):
    """
    Check if a specific port is open on the target host.
    Learned about TCP handshake and how port scanning works at the socket level.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except socket.gaierror:
        return False
    except socket.error:
        return False
    except Exception:
        return False


def port_checker():
    """
    Interactive port checker - scan a host for open ports.
    This is one of the first things I learned about network reconnaissance.
    """
    print(f"\n{Fore.CYAN}  === Port Checker ==={Fore.WHITE}")
    print(f"  Check for open ports on a target host")
    print(f"  {Fore.YELLOW}Only scan systems you have permission to test!{Fore.WHITE}\n")
    
    host = input(f"  Enter target host (IP or domain): ").strip()
    
    if not host:
        print(f"  {Fore.RED}No host provided!{Fore.WHITE}")
        return
    
    # Resolve hostname
    try:
        target_ip = socket.gethostbyname(host)
        print(f"  Resolved {host} to {target_ip}")
    except socket.gaierror:
        print(f"  {Fore.RED}Could not resolve hostname: {host}{Fore.WHITE}")
        return
    
    # Choose scan type
    print(f"\n  Scan options:")
    print(f"  1. Quick scan (common ports)")
    print(f"  2. Custom port range")
    print(f"  3. Specific ports")
    
    choice = input(f"  Select option (1-3): ").strip()
    
    ports_to_scan = []
    
    if choice == '1':
        ports_to_scan = sorted(COMMON_PORTS.keys())
        print(f"\n  {Fore.YELLOW}Scanning {len(ports_to_scan)} common ports...{Fore.WHITE}")
    elif choice == '2':
        try:
            start_port = int(input("  Start port: ").strip())
            end_port = int(input("  End port: ").strip())
            if 1 <= start_port <= 65535 and 1 <= end_port <= 65535 and start_port <= end_port:
                ports_to_scan = range(start_port, end_port + 1)
                if end_port - start_port > 1000:
                    print(f"  {Fore.YELLOW}Warning: Large range ({end_port - start_port + 1} ports). This may take a while.{Fore.WHITE}")
            else:
                print(f"  {Fore.RED}Invalid port range!{Fore.WHITE}")
                return
        except ValueError:
            print(f"  {Fore.RED}Invalid input!{Fore.WHITE}")
            return
    elif choice == '3':
        port_input = input("  Enter ports (comma-separated, e.g. 22,80,443): ").strip()
        try:
            ports_to_scan = [int(p.strip()) for p in port_input.split(',')]
        except ValueError:
            print(f"  {Fore.RED}Invalid port format!{Fore.WHITE}")
            return
    else:
        print(f"  {Fore.RED}Invalid option.{Fore.WHITE}")
        return
    
    # Perform scan
    start_time = datetime.now()
    open_ports = []
    closed_count = 0
    
    print(f"\n  {Fore.CYAN}Scanning {host} ({target_ip})...{Fore.WHITE}\n")
    print(f"  {'Port':<10} {'State':<12} {'Service':<15}")
    print(f"  {'-'*10} {'-'*12} {'-'*15}")
    
    for port in ports_to_scan:
        if scan_port(target_ip, port):
            service = COMMON_PORTS.get(port, 'Unknown')
            open_ports.append((port, service))
            print(f"  {port:<10} {Fore.GREEN}OPEN{Fore.WHITE}       {service:<15}")
        else:
            closed_count += 1
    
    # Summary
    end_time = datetime.now()
    duration = end_time - start_time
    
    print(f"\n  {Fore.CYAN}Scan Complete{Fore.WHITE}")
    print(f"  Host: {host} ({target_ip})")
    print(f"  Open ports: {len(open_ports)}")
    print(f"  Closed/filtered: {closed_count}")
    print(f"  Scan duration: {duration}")
    
    if open_ports:
        print(f"\n  {Fore.YELLOW}Open Ports Summary:{Fore.WHITE}")
        for port, service in open_ports:
            risk = assess_risk(port, service)
            print(f"  {port}/tcp — {service} — {risk}")
    
    # Security notes
    if open_ports:
        print(f"\n  {Fore.YELLOW}Security Notes I've Learned:{Fore.WHITE}")
        for port, service in open_ports:
            if service in ['Telnet', 'FTP']:
                print(f"  {Fore.RED}⚠ Port {port} ({service}): Uses cleartext protocols — very insecure!{Fore.WHITE}")
            elif service == 'RDP':
                print(f"  {Fore.YELLOW}⚠ Port {port} ({service}): Common target for brute force attacks{Fore.WHITE}")
            elif service == 'SMB':
                print(f"  {Fore.YELLOW}⚠ Port {port} ({service}): Exploited by EternalBlue and other malware{Fore.WHITE}")
            elif service == 'Redis' and port == 6379:
                print(f"  {Fore.RED}⚠ Port {port} ({service}): Often left unauthenticated — check access!{Fore.WHITE}")
            elif service == 'MongoDB' and port == 27017:
                print(f"  {Fore.RED}⚠ Port {port} ({service}): Frequently exposed without auth — check access!{Fore.WHITE}")


def assess_risk(port, service):
    """Assess the risk level of an open port - learned this from studying attack surfaces"""
    high_risk = ['Telnet', 'FTP', 'RDP', 'SMB', 'Redis', 'MongoDB', 'VNC']
    medium_risk = ['SSH', 'MySQL', 'PostgreSQL', 'SMTP', 'POP3', 'IMAP']
    
    if service in high_risk:
        return f"{Fore.RED}HIGH RISK{Fore.WHITE}"
    elif service in medium_risk:
        return f"{Fore.YELLOW}MEDIUM RISK{Fore.WHITE}"
    else:
        return f"{Fore.GREEN}LOW RISK{Fore.WHITE}"


if __name__ == '__main__':
    port_checker()
