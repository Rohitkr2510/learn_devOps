from __main__ import LAB, PROJECT, check
from scripts.cluster import cluster, health, read, wait

with cluster(PROJECT) as (k, image):
    k("apply", "-f", LAB / "claim.yaml")
    manifest = k("set", "image", "--local", "-f", LAB / "deployment.yaml", "api=" + image, "-o", "json")
    k("apply", "-f", "-", data=manifest)
    k("expose", "deployment", "tasks", "--port=8000")

    def pod():
        items = read(k, "pods", "-l", "app=tasks")["items"]
        return items[0] if items else {}

    def unscheduled():
        for condition in pod().get("status", {}).get("conditions", []):
            if condition.get("reason") == "Unschedulable" and "selector" in condition["message"]:
                print("Pending", condition["message"], flush=True)
                return True
        return False

    wait(unscheduled, "evidence of the missing node label")
    check(choice == 1, "Compare the pod selector against the node labels.")
    k("patch", "deployment", "tasks", "--type=merge", "-p",
      '{"spec":{"template":{"spec":{"nodeSelector":null}}}}')
    k("rollout", "status", "deployment/tasks", "--timeout=110s", timeout=120)
    wait(lambda: health(k), "service after scheduling")
    volume = read(k, "pvc", "records")["spec"]["volumeName"]
    original = pod()["metadata"]
    k("exec", original["name"], "--", "python", "-c",
      "from pathlib import Path; Path('/records/task').write_text('release rehearsal')")
    k("delete", "pod", original["name"])
    wait(lambda: pod().get("metadata", {}).get("uid") not in (None, original["uid"]) and health(k),
         "replacement serving traffic")
    current = pod()["metadata"]
    saved = k("exec", current["name"], "--", "cat", "/records/task")
    check(saved == "release rehearsal" and read(k, "pvc", "records")["spec"]["volumeName"] == volume,
          "Check the original claim and its mounted file.")
    print("Recovered", saved, "on", current["name"], "using", volume)
