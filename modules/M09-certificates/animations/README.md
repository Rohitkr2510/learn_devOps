# Secure browser connections simulation

Step through [the offline animation](../slides.html) with the arrow keys. Pause before the final frame and predict the outcome.

**Issue** · `subjectAltName=DNS:localhost`

A temporary certificate lists the local host name.

**Reject** · `tasks.invalid`

The name differs even though the issuer is trusted.

**Verify** · `localhost`

Repeat the encrypted handshake with the matching name and full checks enabled.
