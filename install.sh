#!/bin/bash

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

if [ "$EUID" -ne 0 ]; then
  echo -e "${RED}[!] Please run as root (sudo bash install.sh)${NC}"
  exit 1
fi

echo -e "${YELLOW}[*] Fixing DNS...${NC}"
echo "nameserver 8.8.8.8" > /etc/resolv.conf

echo -e "${YELLOW}[*] Updating package lists...${NC}"
apt update -qq

echo -e "${YELLOW}[*] Installing system dependencies...${NC}"
apt install -y hostapd aircrack-ng openssl iw net-tools dnsmasq \
  macchanger hashcat tmux python3 python3-pip python3-scapy \
  python3-flask python3-netaddr python3-colorama wordlists

if [ -f "/usr/share/wordlists/rockyou.txt.gz" ] && [ ! -f "/usr/share/wordlists/rockyou.txt" ]; then
    echo -e "${YELLOW}[*] Extracting rockyou.txt wordlist...${NC}"
    gunzip /usr/share/wordlists/rockyou.txt.gz
fi

echo -e "${YELLOW}[*] Creating local directories...${NC}"
mkdir -p certs loot report

echo -e "${YELLOW}[*] Setting permissions...${NC}"
chmod +x eapx.py

echo -e "${YELLOW}[*] Running setup and generating certificates...${NC}"
python3 eapx.py setup

echo -e "\n${GREEN}[+] Installation Complete!${NC}"
echo -e "${GREEN}Usage: sudo python3 eapx.py menu${NC}\n"
