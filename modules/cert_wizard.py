import subprocess
import os

def generate_certs(cn="FakeRADIUS", org="Corp", country="US"):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    cert_dir = os.path.join(base_dir, "certs")
    os.makedirs(cert_dir, exist_ok=True)

    print("[*] Generating CA certificate...")
    subprocess.run([
        "openssl", "req", "-new", "-x509", "-nodes",
        "-keyout", os.path.join(cert_dir, "ca.key"),
        "-out",    os.path.join(cert_dir, "ca.pem"),
        "-days",   "3650",
        "-subj",   f"/C={country}/O={org}/CN={cn}-CA"
    ], check=True, stderr=subprocess.DEVNULL)
    print(f"[+] Created CA key and certificate in {cert_dir}")

    print("[*] Generating server key and CSR...")
    subprocess.run([
        "openssl", "req", "-new", "-nodes",
        "-keyout", os.path.join(cert_dir, "server.key"),
        "-out",    os.path.join(cert_dir, "server.csr"),
        "-subj",   f"/C={country}/O={org}/CN={cn}"
    ], check=True, stderr=subprocess.DEVNULL)
    print(f"[+] Created server key and CSR in {cert_dir}")

    print("[*] Signing server certificate with CA...")
    subprocess.run([
        "openssl", "x509", "-req",
        "-in",          os.path.join(cert_dir, "server.csr"),
        "-CA",          os.path.join(cert_dir, "ca.pem"),
        "-CAkey",       os.path.join(cert_dir, "ca.key"),
        "-CAcreateserial",
        "-out",         os.path.join(cert_dir, "server.pem"),
        "-days",        "3650"
    ], check=True, stderr=subprocess.DEVNULL)
    print(f"[+] Created and signed server certificate in {cert_dir}")

    print(f"\n[+] Fake RADIUS Certificates generated successfully.")
