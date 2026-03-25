# EAPx — WPA2-Enterprise Attack Framework

```
███████╗ █████╗ ██████╗ ██╗  ██╗
██╔════╝██╔══██╗██╔══██╗╚██╗██╔╝
█████╗  ███████║██████╔╝ ╚███╔╝
██╔══╝  ██╔══██║██╔═══╝  ██╔██╗
███████╗██║  ██║██║     ██╔╝ ██╗
╚══════╝╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝
```

**EAPx** is an all-in-one WPA2-Enterprise (802.1X/EAP) penetration testing framework built for authorized red-team engagements. It automates the full attack chain — from network discovery and EAP method fingerprinting to evil twin deployment, credential capture, and offline hash cracking.

> ⚠️ **Legal Disclaimer:** This tool is intended for **authorized security testing only**. Unauthorized use against networks you do not own or have explicit permission to test is **illegal**. The author assumes no liability for misuse.

---

## Installation

### Requirements
- **OS:** Kali Linux (recommended) or any Debian-based distro
- **Hardware:** Wireless adapter that supports **monitor mode** and **packet injection**
- **Python:** 3.10+
- **Privileges:** Root access (required for monitor mode, hostapd, and raw sockets)

### Quick Install (Kali Linux)
```bash
git clone https://github.com/babySAMRAT/eapx.git
cd eapx
sudo bash install.sh
```

---

## Quick Start
The fastest way to get started is the interactive menu:
```bash
sudo python3 eapx.py menu
```

---

## CLI Reference

EAPx uses a subcommand-based CLI. It automatically manages monitor mode on whichever base interface (`wlan0`) you provide.

### `menu`
```bash
sudo python3 eapx.py menu
```
Interactive numbered menu guiding you through every attack mode.

### `setup`
```bash
sudo python3 eapx.py setup
```
Checks for required underlying binaries and generates fake CA and RADIUS server certificates in the `certs/` directory.

### `scan`
```bash
sudo python3 eapx.py scan -i <interface> [-t <seconds>]
```
Scans the airwaves and filters specifically for WPA2-Enterprise (`AUTH = MGT`) networks.

### `attack` (Full Pipeline)
```bash
sudo python3 eapx.py attack -i <interface> [options]
```
The main driver. It chains multiple modules together for a complete automated attack workflow:
1. Probes the real AP for EAP methods.
2. Harvests usernames passively (`identity`).
3. Starts the auto-cracker watching for hashes.
4. Spawns the `deauth` daemon against the target.
5. Launches the Evil Twin AP (MAC cloned, TX boosted).
6. Generates a markdown report upon exit.

*(Flags like `--no-deauth`, `--no-clone-mac` allow you to disable individual steps. See `--help` for details.)*

### `deauth`
```bash
sudo python3 eapx.py deauth -i <interface> --bssid <AP_MAC> [--client <MAC>] [--continuous]
```
Forces clients offline to trigger reconnections.

### `harvest`
```bash
sudo python3 eapx.py harvest -i <interface> [-t <seconds>]
```
Passively sniffs 802.1X traffic to extract plaintext EAP identities off the wire.

### `karma`
```bash
sudo python3 eapx.py karma -i <interface>
```
Listens for 802.11 probe requests and dynamically spawns fake APs for every SSID clients are requesting.

### `portal`
```bash
sudo python3 eapx.py portal -i <interface> --essid <SSID>
```
Launches an open Rogue AP and serves a fake Corporate Login page to phish domain credentials.

### `crack`
```bash
sudo python3 eapx.py crack -f loot/hashes.txt -m 5600
```
Runs Hashcat against the captured handshakes using `rockyou.txt` and the `best64` rule set.

### `report`
```bash
sudo python3 eapx.py report
```
Generates a markdown pentest report in `report/` based on evidence found in the `loot/` directory.

---

## Loot
All captured data goes into the automatically generated `loot/` folder:
- **identities.txt**: Harvested usernames.
- **hashes.txt**: Captured NetNTLMv1/v2 handshakes from the Evil Twin.
- **cracked_passwords.txt**: Passwords successfully cracked by the background hashcat daemon.
- **ad_creds.txt**: Domain credentials snagged by the hostile portal.
