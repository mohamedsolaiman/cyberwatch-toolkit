# WiFi Scanner Module
# I built this while learning about wireless network security
# Scans nearby WiFi networks and reports security information
# -- Mohamed Solaiman

import subprocess
import re
import sys
from colorama import Fore


def wifi_scanner():
    """
    Scan nearby wireless networks and gather security information.
    Learned about WiFi security protocols (WEP, WPA, WPA2, WPA3) and
    why using open networks is dangerous.
    """
    print(f"\n{Fore.CYAN}  === WiFi Network Scanner ==={Fore.WHITE}")
    print(f"  {Fore.YELLOW}Scanning for nearby wireless networks...{Fore.WHITE}\n")
    
    networks = []
    
    # Try using nmcli (Linux) first
    try:
        result = subprocess.run(
            ['nmcli', '-t', '-f', 'SSID,SIGNAL,SECURITY,FREQ,CHAN', 'dev', 'wifi', 'list'],
            capture_output=True, text=True, timeout=30
        )
        
        if result.returncode == 0:
            for line in result.stdout.strip().split('\n'):
                if line and not line.startswith('--'):
                    parts = line.split(':')
                    if len(parts) >= 4:
                        ssid = parts[0] if parts[0] else '[Hidden]'
                        signal = parts[1] if parts[1] else 'N/A'
                        security = parts[2] if parts[2] else 'Open (UNSECURE!)'
                        freq = parts[3] if parts[3] else 'N/A'
                        chan = parts[4] if parts[4] else 'N/A'
                        
                        networks.append({
                            'ssid': ssid,
                            'signal': signal,
                            'security': security,
                            'freq': freq,
                            'chan': chan
                        })
    except FileNotFoundError:
        print(f"  {Fore.YELLOW}nmcli not found. Trying alternative method...{Fore.WHITE}")
    except subprocess.TimeoutExpired:
        print(f"  {Fore.RED}Scan timed out.{Fore.WHITE}")
    except Exception as e:
        print(f"  {Fore.RED}Error with nmcli: {e}{Fore.WHITE}")
    
    # Try using iwconfig/iw as alternative (Linux)
    if not networks:
        try:
            result = subprocess.run(
                ['iw', 'dev', 'wlan0', 'scan', 'ap-force'],
                capture_output=True, text=True, timeout=30
            )
            if result.returncode == 0:
                current_network = {}
                for line in result.stdout.split('\n'):
                    line = line.strip()
                    if line.startswith('SSID:'):
                        current_network['ssid'] = line.split(':', 1)[1].strip()
                    elif line.startswith('signal:'):
                        current_network['signal'] = line.split(':', 1)[1].strip()
                    elif 'RSN:' in line or 'WPA:' in line:
                        current_network['security'] = 'WPA2/WPA3'
                    elif line.startswith('DS Parameter set: channel'):
                        current_network['chan'] = line.split('channel')[1].strip()
                    
                    if 'ssid' in current_network and line == '':
                        if current_network.get('ssid'):
                            current_network.setdefault('security', 'Open (UNSECURE!)')
                            networks.append(current_network)
                        current_network = {}
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
    
    if not networks:
        print(f"  {Fore.YELLOW}No networks found or WiFi scanning tools not available.{Fore.WHITE}")
        print(f"  {Fore.YELLOW}Make sure you have nmcli or iw installed and WiFi is enabled.{Fore.WHITE}")
        print(f"\n  {Fore.CYAN}Alternative: Manual scan tips{Fore.WHITE}")
        print(f"  - On Linux: nmcli dev wifi list")
        print(f"  - On Windows: netsh wlan show networks")
        print(f"  - On macOS: /System/Library/PrivateFrameworks/Apple80211.framework/Versions/Current/Resources/airport -s")
        return
    
    # Display results
    print(f"  {'SSID':<30} {'Signal':<10} {'Security':<20} {'Channel':<8}")
    print(f"  {'-'*30} {'-'*10} {'-'*20} {'-'*8}")
    
    for net in sorted(networks, key=lambda x: int(x.get('signal', 0)) if x.get('signal', '0').isdigit() else 0, reverse=True):
        ssid = net.get('ssid', 'Unknown')[:28]
        signal = net.get('signal', 'N/A')
        security = net.get('security', 'Unknown')
        chan = net.get('chan', 'N/A')
        
        # Color code by security
        if 'Open' in security or security == 'Open (UNSECURE!)':
            sec_color = Fore.RED
        elif 'WEP' in security:
            sec_color = Fore.RED
        elif 'WPA3' in security:
            sec_color = Fore.GREEN
        elif 'WPA2' in security:
            sec_color = Fore.YELLOW
        else:
            sec_color = Fore.WHITE
        
        print(f"  {ssid:<30} {signal:<10} {sec_color}{security:<20}{Fore.WHITE} {chan:<8}")
    
    # Security analysis
    print(f"\n  {Fore.CYAN}Security Analysis:{Fore.WHITE}")
    open_count = sum(1 for n in networks if 'Open' in n.get('security', ''))
    wep_count = sum(1 for n in networks if 'WEP' in n.get('security', ''))
    wpa_count = sum(1 for n in networks if 'WPA2' in n.get('security', '') and 'WPA3' not in n.get('security', ''))
    wpa3_count = sum(1 for n in networks if 'WPA3' in n.get('security', ''))
    
    print(f"  Total networks found: {len(networks)}")
    if open_count:
        print(f"  {Fore.RED}Open (unsecured): {open_count}{Fore.WHITE} — Avoid these!")
    if wep_count:
        print(f"  {Fore.RED}WEP (broken): {wep_count}{Fore.WHITE} — Easily cracked!")
    if wpa_count:
        print(f"  {Fore.YELLOW}WPA2: {wpa_count}{Fore.WHITE} — Secure but has some vulnerabilities")
    if wpa3_count:
        print(f"  {Fore.GREEN}WPA3: {wpa3_count}{Fore.WHITE} — Most secure protocol")
    
    print(f"\n  {Fore.YELLOW}WiFi Security Tips I Learned:{Fore.WHITE}")
    print("  - Never connect to open/public WiFi without a VPN")
    print("  - WEP is completely broken — avoid networks using it")
    print("  - WPA3 is the current best standard")
    print("  - Evil twin attacks can mimic legitimate networks")


if __name__ == '__main__':
    wifi_scanner()
