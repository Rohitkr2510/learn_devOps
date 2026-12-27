"""Issue two disposable service certificates and verify policy boundaries."""
import json
import secrets
from . import BAO, wait


def rotate(lab, choice, check):
    admin = secrets.token_urlsafe(32)
    lab.launch("identity", BAO, "server", "-dev", "-dev-listen-address=127.0.0.1:8200",
               options=["--entrypoint", "/bin/bao", "--user", "10001:10001", "--log-driver", "none"],
               env={"HOME": "/tmp", "BAO_DEV_ROOT_TOKEN_ID": admin})

    def bao(*args, token=admin, **kwargs):
        return lab.execute("identity", "bao", *args, env={"BAO_ADDR": "http://127.0.0.1:8200",
                           "BAO_TOKEN": token}, **kwargs)

    wait(lambda: bao("status", strict=False).returncode == 0, "OpenBao")
    bao("secrets", "enable", "pki")
    bao("write", "pki/root/generate/internal", "common_name=Practice Authority", "ttl=24h")
    bao("write", "pki/roles/tasks", "allowed_domains=tasks.test", "allow_bare_domains=true", "max_ttl=1h")
    for name, rules in [
        ("reader", 'path "pki/cert/ca" { capabilities = ["read"] }'),
        ("issuer", 'path "pki/issue/tasks" { capabilities = ["update"] }'),
    ]:
        bao("policy", "write", name, "-", data=rules)
    reader, issuer = [bao("token", "create", "-field=token", "-ttl=10m", "-policy=" + role)
                      for role in ("reader", "issuer")]

    def denied():
        # A successful identity lookup distinguishes a policy denial from an invalid token.
        bao("token", "lookup", token=reader)
        result = bao("write", "pki/issue/tasks", "common_name=tasks.test", token=reader, strict=False)
        check(result.returncode != 0 and "403" in result.stderr, "Expected a policy denial for the reader.")
        print("Restricted reader denied (403)", flush=True)

    def issue():
        response = bao("write", "-format=json", "pki/issue/tasks", "common_name=tasks.test",
                       "ttl=15m", token=issuer)
        return json.loads(response)["data"]["serial_number"]

    denied()
    original = issue()
    check(choice != 3, "Keep the reader restricted. Use the existing issuer.")
    current = issue() if choice == 1 else original
    check(current != original, "A rotation needs a new serial number.")
    bao("write", "pki/revoke", "serial_number=" + original)
    old = json.loads(bao("read", "-format=json", "pki/cert/" + original))["data"]
    new = json.loads(bao("read", "-format=json", "pki/cert/" + current))["data"]
    check(old["revocation_time"] > 0 and new["revocation_time"] == 0, "Check both certificate states.")
    print("Original revoked. Replacement active.")
    denied()
