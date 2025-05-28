# Learning Log — CyberWatch Toolkit

## My Cybersecurity Learning Journey — Level 2

This document tracks what I learned while building CyberWatch Toolkit, my second and more ambitious cybersecurity project. After building CyberScout (a simple OSINT username scanner), I wanted to tackle more complex security concepts.

---

## January 2025 — Starting the Toolkit

### Week 1-2: Planning & Architecture
- Decided to build a modular toolkit instead of a single-purpose tool
- Learned about CLI architecture with argparse
- Designed the module system — each security tool is a separate Python module
- Studied how professional security tools organize their code

### Week 3: API Configuration System
- Built the API configuration module (`apicon`)
- Learned about JSON-based configuration files
- Key lesson: Never hardcode API keys in source code
- Implemented a skeleton config for new users

### Week 4: Banner and UI
- Created the ASCII art banner — had fun designing it
- Learned about terminal colors with `colorama`
- User experience matters even in CLI tools

---

## February 2025 — OSINT Modules

### Week 1: Shodan Integration
- Learned about Shodan — the "search engine for the Internet of Things"
- Shodan can find internet-connected devices (cameras, routers, servers)
- Requires an API key (paid service for full features)
- Studied how APIs work and how to make authenticated requests

### Week 2: Phone Number Lookup (NumLook)
- Built the phone number lookup module
- Learned about phone number validation and carrier identification
- Different countries have different phone number formats
- API rate limiting is a real concern

### Week 3: IP Geolocation (GeoLock)
- Studied IP geolocation and how it works
- IP addresses can reveal approximate physical location
- Learned about IP ranges and how they're assigned
- Accuracy varies — city-level is usually correct, exact location is not

### Week 4: VirusTotal Integration
- Integrated VirusTotal for file and URL scanning
- VT aggregates results from 70+ antivirus engines
- Learned about file hashing (MD5, SHA256) for malware identification
- API keys are essential — free tier has rate limits

---

## March 2025 — Advanced Modules

### Week 1-2: Loki Encryption Toolkit
- This was the most challenging module to understand
- Studied symmetric encryption with Fernet (from cryptography library)
- Key concepts: encryption keys, IVs (initialization vectors), key derivation
- Built encrypt, decrypt, keygen, and probe modules
- Security lesson: Never roll your own crypto — use established libraries

### Week 3: WiFi Scanner
- Built the WiFi scanner module while studying wireless security
- Learned about WiFi security protocols:
  - WEP: Completely broken, never use it
  - WPA: Superseded by WPA2
  - WPA2: Currently most common, but has some vulnerabilities (KRACK)
  - WPA3: Newest standard, most secure
- Evil twin attacks mimic legitimate access points
- Always use a VPN on public WiFi

### Week 4: Port Checker
- Built the port checker while learning about network reconnaissance
- Common ports and their services (22=SSH, 80=HTTP, 443=HTTPS, etc.)
- TCP handshake: SYN → SYN-ACK → ACK
- Open ports = potential attack surface
- Important: Only scan systems you have permission to test!

---

## April 2025 — More Modules

### Week 1: CryptoTrace
- Studied cryptocurrency transaction tracing
- Blockchain is pseudonymous, not anonymous
- Transactions can be traced through the public ledger
- Mixers/tumblers attempt to break the trace (with varying success)

### Week 2: MAC Address Lookup (MACTrace)
- Learned about MAC addresses and OUI (Organizationally Unique Identifier)
- First 3 octets identify the manufacturer
- MAC addresses can be spoofed — don't rely on them for authentication

### Week 3: EXIF Data Tool
- Built the EXIF data module
- Images can contain GPS coordinates, camera info, timestamps
- Critical lesson: Always strip EXIF data before sharing images online
- Learned about `Pillow` library for image manipulation

### Week 4: WiGLE Integration
- WiGLE maps wireless networks worldwide
- Learned about wardriving — mapping WiFi networks while moving
- BSSID (MAC of access point) vs ESSID (network name)
- Security implication: If your WiFi is mapped, attackers know it exists

---

## May 2025 — Polish & Refinement

### Week 1-2: BankIndex Module
- Studied BIN/IIN (Bank Identification Number) lookup
- First 6-8 digits of a credit card identify the issuer
- Sort codes identify banks in the UK and Ireland
- Important for understanding financial fraud patterns

### Week 3: VPN Tools
- Integrated ProtonVPN CLI and OpenVPN
- VPNs are essential for operational security (OpSec)
- Learned about VPN protocols: OpenVPN, WireGuard, IKEv2
- Always use a VPN when conducting security research

### Week 4: Bug Fixes and Testing
- Fixed several import errors
- Improved error handling across all modules
- Tested each module individually
- Added better error messages

---

## June 2025 — Final Polish

### Week 1-2: Code Review
- Reviewed all modules for consistency
- Improved documentation
- Added ethical disclaimers to all modules

### Week 3-4: Documentation
- Wrote this learning log
- Updated README with all module descriptions
- Added security tips throughout the codebase

---

## Key Takeaways

1. **Modular architecture scales better** — each module is independent and testable
2. **API management is critical** — handle keys securely, respect rate limits
3. **Encryption is complex but essential** — always use established libraries
4. **Network security starts with understanding** — know your ports, protocols, and services
5. **Wireless security is often the weakest link** — WEP is broken, WPA3 is the future
6. **OpSec matters** — use VPNs, strip metadata, protect your identity
7. **Ethics are non-negotiable** — always get permission before testing

## Resources I Found Helpful

- Shodan API documentation
- VirusTotal API documentation
- Python `cryptography` library documentation
- OWASP Wireless Security Testing Guide
- NIST Cybersecurity Framework
