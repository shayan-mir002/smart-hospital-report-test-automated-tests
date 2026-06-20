import socket
import sys

# IPv6 address we found
# 2406:da1a:6b0:f611:305b:42dd:10db:90d7
host = "2406:da1a:6b0:f611:305b:42dd:10db:90d7"
port = 5432

print(f"Attempting to connect to [{host}]:{port}...")

try:
    # AF_INET6 for IPv6
    s = socket.socket(socket.AF_INET6, socket.SOCK_STREAM)
    s.settimeout(5)
    s.connect((host, port))
    print("✅ Success! Connected via IPv6.")
    s.close()
except Exception as e:
    print(f"❌ Failed to connect: {e}")
