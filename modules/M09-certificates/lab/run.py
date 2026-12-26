from __main__ import check, run, ROOT, LAB, PROJECT

import socket
import ssl
import threading

run("openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-days", "1",
    "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost",
    "-keyout", "key.pem", "-out", "cert.pem", stderr=-1)
server = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
server.load_cert_chain("cert.pem", "key.pem")
client = ssl.create_default_context(cafile="cert.pem")


def serve(sock):
    with sock:
        try:
            with server.wrap_socket(sock, server_side=True) as stream:
                stream.sendall(b"ready")
        except ssl.SSLError:
            pass  # Client rejected the name.


for name in ("tasks.invalid", ["tasks.invalid", "localhost", "example.invalid"][choice - 1]):
    a, b = socket.socketpair()
    a.settimeout(3)
    b.settimeout(3)
    thread = threading.Thread(target=serve, args=(a,))
    thread.start()
    try:
        with client.wrap_socket(b, server_hostname=name) as channel:
            passed = channel.recv(5) == b"ready"
    except ssl.SSLCertVerificationError as error:
        print(error.verify_message)
        passed = False
    thread.join()
    print(name, passed)
check(passed, "Match a name in the certificate.")
