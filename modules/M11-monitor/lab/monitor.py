import socket
import sys

with socket.create_connection(("127.0.0.1", int(sys.argv[1])), 2) as probe:
    probe.settimeout(0.5)
    try:
        healthy = probe.recv(5) == b"ready"
    except socket.timeout:
        healthy = False
sys.exit([int(not healthy), 0, 1][int(sys.argv[2]) - 1])
