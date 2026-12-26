# Practice sequence

## Guided

**Resolve** · `tasks → 192.0.2.9`

The training record points outside the expected local network.

**Route** · `127.0.0.1 → loopback`

Traffic to this address stays on the computer.

**Probe** · `TCP connect`

Direct success on the same port isolates the incorrect record.

## Independent

The fixture has a working local route and listener but DNS returns a different address. What needs repair?

1. Name record
2. Default route
3. Port number

## Advanced

Predict the result if the listener stops after name repair.
