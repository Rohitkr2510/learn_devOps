from __main__ import check, run, ROOT, LAB, PROJECT

import os
from pathlib import Path

base = os.environ["BASE_IMAGE"]
Path("payload").write_bytes(os.urandom(1024 * 1024))
sizes = []
for tag in ("large", "small"):
    image = PROJECT + ":" + tag
    instruction = "COPY payload /payload" if tag == "large" or choice == 2 else "USER root" if choice == 3 else "USER 10001:10001"
    Path("Dockerfile").write_text(f"FROM {base}\n{instruction}\n")
    run("docker", "build", "--network=none", "-q", "-t", image, ".")
    sizes.append(int(run("docker", "image", "inspect", "-f", "{{.Size}}", image)))
uid = run("docker", "run", "--rm", "--network=none", "--memory=128m", "--cpus=1",
          "--label", f"com.docker.compose.project={PROJECT}", image, "id", "-u")
print("Bytes before and after", sizes, "User number", uid)
check(sizes[1] < sizes[0] and uid == "10001", "Check both size and runtime identity.")
