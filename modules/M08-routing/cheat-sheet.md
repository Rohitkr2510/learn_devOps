# Addresses, routes and ports

Internet Protocol (IP) addresses identify endpoints. A route selects a path. Transmission Control Protocol (TCP) connects two endpoints through ports. The Domain Name System (DNS) supplies addresses.

**Resolve** · `tasks → 192.0.2.9`

The training record points outside the expected local network.

**Route** · `127.0.0.1 → loopback`

Traffic to this address stays on the computer.

**Probe** · `TCP connect`

Direct success on the same port isolates the incorrect record.

## Interview practice

What selects a network path?

A correct local address immediately refuses a connection. What should you inspect next?

Compare a direct connection with the name-based result using the same port. Change one variable per probe.
