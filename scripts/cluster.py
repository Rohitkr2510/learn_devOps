"""P07 dependencies and short-lived, isolated Kind clusters."""
import contextlib
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache") / "learn-devops/p07"
NODE = "kindest/node:v1.34.0"
ARGO = "quay.io/argoproj/argocd:v3.3.2"
REDIS = "redis:8.2.3-alpine"
GIT = "learn-devops-charts:p07"
HASHES = {
    "amd64": ("517ab7fc89ddeed5fa65abf71530d90648d9638ef0c4cde22c2c11f8097b8889",
              "cfda68cba5848bc3b6c6135ae2f20ba2c78de20059f68789c090166d6abc3e2c"),
    "arm64": ("7ea2de9d2d190022ed4a8a4e3ac0636c8a455e460b9a13ccf19f15d07f4f00eb",
              "00b182d103a8a73da7a4d11e7526d0543dcf352f06cc63a1fde25ce9243f49a0"),
}
CORE_HASH = "b7d4d583e2a79a19f190d8d9ed29b8dd9ed3b2c0b9017810b68703c391a2bf2f"


def fetch(name, url, digest):
    target = CACHE / name
    if target.is_file() and hashlib.sha256(target.read_bytes()).hexdigest() == digest:
        return
    with tempfile.NamedTemporaryFile(dir=CACHE, delete=False) as tmp:
        path = Path(tmp.name)
    try:
        subprocess.run(["curl", "-fsSL", "--proto", "=https", "--retry", "2", "-o", path, url],
                       timeout=300, check=True)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError("Unexpected checksum for " + name)
        path.chmod(0o700 if name != "core.yaml" else 0o600)
        path.replace(target)
    finally:
        path.unlink(missing_ok=True)


def prepare():
    from scripts import pilot

    arch = {"x86_64": "amd64", "aarch64": "arm64"}.get(platform.machine())
    if platform.system() != "Linux" or not arch:
        raise ValueError("Use Linux or Ubuntu in WSL with Docker integration for the Kind labs.")
    CACHE.mkdir(parents=True, exist_ok=True)
    kind, kubectl = HASHES[arch]
    fetch("kind", "https://github.com/kubernetes-sigs/kind/releases/download/v0.30.0/kind-linux-" + arch, kind)
    fetch("kubectl", f"https://dl.k8s.io/release/v1.34.0/bin/linux/{arch}/kubectl", kubectl)
    fetch("core.yaml", "https://raw.githubusercontent.com/argoproj/argo-cd/v3.3.2/manifests/core-install.yaml",
          CORE_HASH)
    pilot.prepare()
    for image in (NODE, ARGO, REDIS):
        if subprocess.run(["docker", "image", "inspect", image], capture_output=True).returncode:
            subprocess.run(["docker", "pull", image], timeout=900, check=True)
    lab = ROOT / "modules/M23-gitops/lab"
    subprocess.run(["docker", "build", "-t", GIT, "-f", lab / "git.build", lab], check=True, timeout=600)
    print("[PASS] Cluster tools ready")


def command(*args, data=None, timeout=90, strict=True):
    result = subprocess.run(args, input=data, text=True, capture_output=True, timeout=timeout)
    if strict and result.returncode:
        raise SystemExit((result.stderr or result.stdout)[-1400:])
    return result.stdout.strip() if strict else result


def kind(project, *args):
    if not re.fullmatch("learn-devops-[0-9a-f]{32}", project):
        raise ValueError("Invalid practice cluster name")
    with tempfile.TemporaryDirectory() as private:
        config = Path(private) / "config"
        return command("env", "KUBECONFIG=" + str(config), CACHE / "kind", *args, "--name", project, timeout=300)


def remove(project):
    if (CACHE / "kind").exists():
        kind(project, "delete", "cluster")


def wait(probe, message, seconds=120):
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        if probe():
            return
        time.sleep(2)
    raise SystemExit("Timed out: " + message)


@contextlib.contextmanager
def cluster(project, gitops=False):
    if not (CACHE / "kind").is_file() or not (CACHE / "kubectl").is_file():
        raise SystemExit("Run ./devops prepare-cluster first.")
    image = os.environ.get("BASE_IMAGE")
    if not image:
        from scripts.pilot import image as app_image
        image = app_image()
    config = Path.cwd() / "config"
    images = [image, ARGO, REDIS, GIT] if gitops else [image]
    for item in [NODE, *images]:
        if command("docker", "image", "inspect", item, strict=False).returncode:
            raise SystemExit("Missing " + item + ". Run ./devops prepare-cluster first.")

    def kubectl(*args, **kw):
        return command(CACHE / "kubectl", "--kubeconfig", config, "--context", "kind-" + project,
                       "--request-timeout=120s", *args, **kw)

    try:
        print("Creating private Kind cluster", project, flush=True)
        kind(project, "create", "cluster", "--image", NODE, "--kubeconfig", config, "--wait", "120s")
        if gitops:
            # Docker Desktop stores multi-platform indexes with only the host layers.
            # Import the local architecture explicitly instead of requesting every digest.
            arch = command("docker", "version", "--format", "{{.Server.Arch}}")
            with tempfile.TemporaryFile() as archive:
                subprocess.run(["docker", "save", *images], stdout=archive, check=True, timeout=240)
                archive.seek(0)
                subprocess.run(["docker", "exec", "-i", project + "-control-plane", "ctr",
                                "-n", "k8s.io", "images", "import", "--platform", "linux/" + arch, "-"],
                               stdin=archive, stdout=subprocess.DEVNULL, check=True, timeout=240)
        else:
            kind(project, "load", "docker-image", *images)
        kubectl("wait", "--for=condition=Ready", "node", "--all", "--timeout=90s")
        yield kubectl, image
    finally:
        remove(project)


def read(k, *args):
    return json.loads(k("get", *args, "-o", "json"))


def health(k):
    response = k("get", "--raw", "/api/v1/namespaces/default/services/tasks:8000/proxy/health",
                 strict=False)
    return response.returncode == 0 and json.loads(response.stdout).get("status") == "ok"
