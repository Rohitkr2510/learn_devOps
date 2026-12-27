import hashlib
import json
import secrets

from __main__ import LAB, PROJECT, check
from scripts.cluster import CACHE, CORE_HASH, cluster, command, health, read, wait

check((CACHE / "core.yaml").is_file(), "Run ./devops prepare-cluster first.")
core = (CACHE / "core.yaml").read_bytes()
check(hashlib.sha256(core).hexdigest() == CORE_HASH, "Refresh the Argo CD manifest.")
with cluster(PROJECT, gitops=True) as (k, image):
    node = PROJECT + "-control-plane"
    command("docker", "exec", node, "ctr", "-n", "k8s.io", "images", "tag",
            "docker.io/library/" + image, "docker.io/library/learn-devops-api:cluster")
    k("create", "namespace", "argocd")
    manifest = core.decode().replace("imagePullPolicy: Always", "imagePullPolicy: Never")
    manifest = manifest.replace("public.ecr.aws/docker/library/redis:", "redis:")
    k("apply", "--server-side", "-n", "argocd", "-f", "-", data=manifest)
    # Core has no web server to bootstrap the project or application signing key.
    k("patch", "secret", "argocd-secret", "-n", "argocd", "--type=merge", "--patch-file=/dev/stdin",
      data=json.dumps({"stringData": {"server.secretkey": secrets.token_urlsafe(32)}}))
    k("apply", "-f", LAB / "source.yaml")
    k("rollout", "status", "deployment/source", "--timeout=90s")
    k("wait", "--for=condition=Established", "crd/applications.argoproj.io", "--timeout=60s")
    # Avoid caching a failed comparison while the repository service is still starting.
    for resource in ("deployment/argocd-redis", "deployment/argocd-repo-server",
                     "statefulset/argocd-application-controller"):
        k("rollout", "status", "-n", "argocd", resource, "--timeout=110s", timeout=120)
    k("apply", "-f", LAB / "project.yaml")
    k("apply", "-f", LAB / "application.yaml")

    def status():
        return read(k, "-n", "argocd", "application", "tasks").get("status", {})

    def synced():
        state = status()
        return (state.get("sync", {}).get("status") == "Synced"
                and state.get("health", {}).get("status") == "Healthy")

    try:
        wait(synced, "Argo CD initial sync", 180)
    except SystemExit:
        print(status().get("conditions"), flush=True)
        print(k("get", "pods", "-A"), flush=True)
        raise
    revision = status()["sync"]["revision"]
    print("Git revision", revision, flush=True)
    wait(lambda: health(k), "task service")
    # Exercise the controller before testing Git drift.
    original = read(k, "pods", "-l", "app=tasks")["items"]
    old = original[0]["metadata"]
    k("delete", "pod", old["name"], "--wait=false")
    probes = []

    def replaced():
        probes.append(health(k))
        pods = read(k, "pods", "-l", "app=tasks")["items"]
        ready = {p["metadata"]["uid"] for p in pods if not p["metadata"].get("deletionTimestamp")
                 and any(c["type"] == "Ready" and c["status"] == "True"
                         for c in p["status"].get("conditions", []))}
        return len(ready) == 2 and old["uid"] not in ready

    wait(replaced, "two ready pods after replacement")
    check(all(probes), "Traffic failed during pod replacement.")
    print("Replaced pod under traffic", old["name"], flush=True)
    faulty = json.loads(k("set", "image", "deployment/tasks", "api=learn-devops-api:missing", "-o", "json"))
    check(faulty["spec"]["template"]["spec"]["containers"][0]["image"] == "learn-devops-api:missing",
          "Expected drift on the live deployment.")
    print("Injected failed release", flush=True)
    check(choice == 3, "Keep the healthy Git revision and leave automatic repair enabled.")
    samples = []

    def restored():
        samples.append(health(k))
        workload = read(k, "deployment", "tasks")
        spec = workload["spec"]["template"]["spec"]
        return (len(samples) >= 3 and spec["containers"][0]["image"] == "learn-devops-api:cluster"
                and workload["status"].get("readyReplicas") == 2 and synced())

    wait(restored, "automatic reconciliation", 150)
    k("rollout", "status", "deployment/tasks", "--timeout=90s")
    check(all(samples) and health(k), "Traffic failed during reconciliation.")
    check(status()["sync"]["revision"] == revision, "Check the original commit.")
    print("Argo CD restored Git under traffic. Healthy probes", len(samples))
