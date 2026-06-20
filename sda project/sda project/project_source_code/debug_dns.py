import socket
import sys

hostname = "db.ogknhqgwhelnpvdekpcz.supabase.co"
print(f"Resolving {hostname}...")

try:
    # Try getting all addresses
    infos = socket.getaddrinfo(hostname, 5432)
    print("getaddrinfo results:")
    for family, type, proto, canonname, sockaddr in infos:
        fam_name = "AF_INET" if family == socket.AF_INET else "AF_INET6" if family == socket.AF_INET6 else family
        print(f"  {fam_name}: {sockaddr}")
except Exception as e:
    print(f"Error in getaddrinfo: {e}")

try:
    # Try simplified gethostbyname (IPv4)
    ip = socket.gethostbyname(hostname)
    print(f"gethostbyname (IPv4): {ip}")
except Exception as e:
    print(f"Error in gethostbyname: {e}")
