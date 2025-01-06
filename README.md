# CyberWatch Toolkit 🛡️

> An all-in-one security investigation and OSINT toolkit — my second cybersecurity project, showing my growth from basic OSINT to more complex security concepts.

## About This Project

After building my first OSINT tool (CyberScout), I wanted to level up. CyberWatch Toolkit is a bigger, more ambitious project that combines multiple security modules into one toolkit. Building this taught me about a wide range of security concepts — from VPN security to cryptography to network reconnaissance.

This project represents months of learning about different areas of cybersecurity, and each module taught me something new. I went from simple username lookups to understanding how encryption works, how to trace crypto transactions, and how to gather intelligence from multiple sources.

## Features

### Security Modules
- **VPN Tools** — ProtonVPN CLI integration and OpenVPN profile management
- **Loki Encryption** — File encryption/decryption toolkit (studied symmetric encryption)
- **API Configuration** — Centralized API key management for all modules

### OSINT Modules
- **Shodan** — Internet-connected device search (requires API key)
- **NumLook** — Phone number lookup and carrier identification
- **GeoLock** — IP geolocation and tracking
- **CryptoTrace** — Cryptocurrency transaction tracing
- **MACTrace** — MAC address vendor lookup
- **VirusTotal** — File and URL scanning via VT API
- **WiGLE** — Wireless network lookup (SSID/BSSID search)
- **BankIndex** — BIN/IIN and sort code lookup
- **Exif** — EXIF data extraction and removal from images
- **FlightInfo** — Flight information lookup
- **Falcon** — Additional reconnaissance module
- **YTD** — YouTube downloader (learned about web scraping)
- **RecPull** — Record pulling from various sources

### New Modules I Added
- **WiFi Scanner** — Scan nearby wireless networks and gather security info
- **Port Checker** — Check open ports on a target host

## Installation

1. Clone this repository
2. `cd` to the project directory
3. Install dependencies:
```bash
pip install -r requirements.txt
```
4. Run the toolkit:
```bash
python3 cyberwatch.py
```

*Note: protonvpn-cli is required for the 'pvpn' command*
*Note: openvpn CLI is required for the 'ovpn' command*

## API Configuration

To configure the APIs necessary for certain modules, use the 'apicon' command or manually edit `/src/modules/var/pipes/api_config.json`.

**⚠️ Warning: Never push your API keys to a public repository!**

## Usage

```bash
# API configuration
python3 cyberwatch.py -apicon

# Security tools
python3 cyberwatch.py -pvpn          # ProtonVPN
python3 cyberwatch.py -ovpn          # OpenVPN

# OSINT tools
python3 cyberwatch.py -shodan        # Shodan search
python3 cyberwatch.py -geolock       # IP geolocation
python3 cyberwatch.py -numlook       # Phone lookup
python3 cyberwatch.py -vt            # VirusTotal scan
python3 cyberwatch.py -wigle         # Wireless network search
python3 cyberwatch.py -mactrace      # MAC vendor lookup
python3 cyberwatch.py -cryptotrace   # Crypto transaction trace
python3 cyberwatch.py -bankindex     # BIN/IIN lookup
python3 cyberwatch.py -exif          # EXIF data tool

# Encryption tools
python3 cyberwatch.py -lokiencrypt   # Encrypt files
python3 cyberwatch.py -lokidecrypt   # Decrypt files
python3 cyberwatch.py -lokigen       # Generate encryption key
python3 cyberwatch.py -lokiprobe     # Probe encrypted files

# Enumeration
python3 cyberwatch.py -recpull       # Pull records
```

## Ethical Disclaimer ⚠️

This toolkit is built for **educational purposes** and **authorized security testing only**. I built these tools as part of my cybersecurity learning journey. Always:

- Obtain proper authorization before conducting any security testing
- Respect privacy laws and regulations in your jurisdiction
- Do not use these tools for any malicious or illegal purpose
- Only scan networks and systems you have permission to test
- Follow responsible disclosure practices

The author is not responsible for any misuse of this toolkit.

## Learning Journey

Check out [LEARNING_LOG.md](LEARNING_LOG.md) for detailed notes on what I learned while building each module.

## Requirements

- Python 3.x
- See `requirements.txt` for dependencies
