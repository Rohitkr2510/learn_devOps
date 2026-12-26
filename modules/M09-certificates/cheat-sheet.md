# Secure browser connections

Hypertext Transfer Protocol (HTTP) carries web requests. Its secure form (HTTPS) uses Transport Layer Security (TLS) to encrypt traffic and check identity. A trusted certificate must also cover the requested name.

**Issue** · `subjectAltName=DNS:localhost`

A temporary certificate lists the local host name.

**Reject** · `tasks.invalid`

The name differs even though the issuer is trusted.

**Verify** · `localhost`

Repeat the encrypted handshake with the matching name and full checks enabled.

## Interview practice

What protects an HTTPS connection?

You must keep a new service name. What is the durable fix?

Trust and matching names are separate checks. A correct issuer alone cannot fix a name mismatch.
