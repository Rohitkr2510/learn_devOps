from __main__ import check, run, ROOT, LAB, PROJECT

import socket
from pathlib import Path

monitor = Path(__file__).with_name("monitor.py")
codes = []
with socket.socket() as server:
    server.bind(("127.0.0.1", 0))
    server.listen()
    server.settimeout(3)
    for healthy in (False, True):
        if healthy:
            with server.accept()[0]:
                pass  # Drain the stalled client.
            import threading

            def respond():
                with server.accept()[0] as connection:
                    connection.sendall(b"ready")

            worker = threading.Thread(target=respond)
            worker.start()
        codes.append(run("python3", str(monitor), str(server.getsockname()[1]), str(choice), ok=False).returncode)
        if healthy:
            worker.join()
print("Probe exit codes", codes)
check(codes == [1, 0], "Report failures and recovery separately.")
