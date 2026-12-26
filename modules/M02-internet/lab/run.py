from __main__ import check, run, ROOT, LAB, PROJECT

import socket

directory = {"tasks.local": "127.0.0.1"}
with socket.socket() as server:
    server.bind((directory["tasks.local"], 0))
    address = server.getsockname()
    with socket.socket() as probe:
        probe.settimeout(2)
        print("Address", address, "connection result", probe.connect_ex(address))
    check(choice == 1, "An address was found. Which process should accept the connection?")
    server.listen()
    with socket.create_connection(address, 2):
        print("Connected after starting listener")
