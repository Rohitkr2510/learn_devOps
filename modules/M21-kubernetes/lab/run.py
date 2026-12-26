from __main__ import LAB, PROJECT, check
from scripts.cluster import cluster, health, read, wait

with cluster(PROJECT) as (k, image):
    manifest = k("set", "image", "--local", "-f", LAB / "deployment.yaml", "api=" + image, "-o", "json")
    k("apply", "-f", "-", data=manifest)
    k("expose", "deployment", "tasks", "--port=8000")
    k("rollout", "status", "deployment/tasks", "--timeout=90s")
    old = read(k, "pods", "-l", "app=tasks")["items"][0]["metadata"]
    print("Original", old["name"], old["uid"], flush=True)
    check(choice == 2, "Keep the Deployment at one replica and remove only its managed pod.")
    k("delete", "pod", old["name"], "--timeout=60s")

    def replaced():
        for pod in read(k, "pods", "-l", "app=tasks")["items"]:
            if pod["metadata"]["uid"] != old["uid"] and any(
                    c["type"] == "Ready" and c["status"] == "True" for c in pod["status"].get("conditions", [])):
                print("Replacement ready", pod["metadata"]["uid"], flush=True)
                return True
        return False

    wait(replaced, "replacement pod")
    wait(lambda: health(k), "Service returning a healthy task response")
    print("Service healthy")
