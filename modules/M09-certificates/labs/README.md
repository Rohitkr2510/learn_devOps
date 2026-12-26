# Practice sequence

## Guided

**Issue** · `subjectAltName=DNS:localhost`

A temporary certificate lists the local host name.

**Reject** · `tasks.invalid`

The name differs even though the issuer is trusted.

**Verify** · `localhost`

Repeat the encrypted handshake with the matching name and full checks enabled.

## Independent

A trusted practice certificate covers localhost only. Which name will pass identity checks?

1. tasks.invalid
2. localhost
3. example.invalid

## Advanced

Explain how to add another trusted name without bypassing verification.
