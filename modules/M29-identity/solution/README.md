# Worked solution

Choose 1 · Issue with the issuer role, verify the new serial and revoke the old certificate. The authority records the old certificate as revoked. Repeat the reader check to detect permission changes.

After starting this session, run `./devops lab verify M29 --choice 1`. Expect `[PASS] Verified M29`.

This lab runs a temporary OpenBao development server inside a network-isolated container. Its short-lived issuer and reader tokens are generated for this run. The reader can read the public authority certificate. The issuer can request a certificate only through the configured role. No private keys or access tokens belong in your evidence.
