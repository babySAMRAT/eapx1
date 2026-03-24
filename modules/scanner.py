import subprocess
import time
import os

def scan_enterprise_networks(iface, duration=15):
    print(f"\n[*] Scanning for WPA2-Enterprise networks on {iface} ({duration}s)...")

    out_file = "/tmp/eapx_scan"

    proc = subprocess.Popen([
        "airodump-ng", iface,
        "--output-format", "csv",
        "-w", out_file,
        "--write-interval", "1"
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    time.sleep(duration)
    proc.terminate()
    time.sleep(1)

    csv_file = out_file + "-01.csv"
    networks = []

    if not os.path.exists(csv_file):
        print("[!] Scan file not found. Is adapter in monitor mode?")
        return []

    with open(csv_file, "r", errors="ignore") as f:
        lines = f.readlines()

    for line in lines:
        parts = [p.strip() for p in line.split(",")]
        if len(parts) < 14:
            continue
        bssid   = parts[0].strip()
        channel = parts[3].strip()
        auth    = parts[7].strip()
        essid   = parts[13].strip()

        if auth == "MGT" and essid and len(bssid) == 17:
            networks.append({
                "bssid":   bssid,
                "channel": channel,
                "essid":   essid
            })

    # Remove duplicates
    seen, unique = set(), []
    for n in networks:
        key = n["essid"] + n["bssid"]
        if key not in seen:
            seen.add(key)
            unique.append(n)

    return unique


def interactive_target_select(iface, duration=15):
    networks = scan_enterprise_networks(iface, duration)

    if not networks:
        print("[!] No WPA2-Enterprise networks found.")
        return None

    print("\n╔═══╦══════════════════════╦═══════════════════╦══════════╗")
    print("║ # ║ BSSID                ║ ESSID             ║ Channel  ║")
    print("╠═══╬══════════════════════╬═══════════════════╬══════════╣")
    for i, net in enumerate(networks):
        print(f"║ {i+1} ║ {net['bssid']:<20} ║ {net['essid']:<17} ║ ch {net['channel']:<5} ║")
    print("╚═══╩══════════════════════╩═══════════════════╩══════════╝")

    try:
        choice = int(input("\n[?] Select target number: ")) - 1
        if 0 <= choice < len(networks):
            selected = networks[choice]
            print(f"\n[+] Target: {selected['essid']} | {selected['bssid']} | ch{selected['channel']}")
            return selected
    except (ValueError, KeyboardInterrupt):
        pass

    print("[!] Invalid selection")
    return None
