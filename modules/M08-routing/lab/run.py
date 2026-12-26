from __main__ import check, run, ROOT, LAB, PROJECT

import socket

with socket.socket() as server:
    server.bind(("127.0.0.1", 0))
    server.listen()
    address = server.getsockname()
    with socket.create_connection(address, 2):
        print("Direct connection succeeds:", address)
    record = "127.0.0.1" if choice == 1 else "192.0.2.9"
    print("Local name record", record)
    check(record == address[0], "Compare the name record with the working address.")
    with socket.create_connection((record, address[1]), 2):
        print("Corrected route succeeds")
