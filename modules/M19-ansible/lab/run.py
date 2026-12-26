from __main__ import check, LAB, PROJECT

import re
from scripts.delivery import machine, ANSIBLE

inventory = artifacts.get("inventory", LAB / "inventory")
hosts = inventory.read_text().split()
check(hosts == ["web1", "web2"], "Check the two expected hosts.")
for host in hosts:
    execute = machine(PROJECT, ANSIBLE, host, inventory, LAB / "site.yml")
    if choice == 3 and host == "web2":
        check(False, "The second host still needs configuration.")
    for attempt in range(2):
        report = execute("ansible-playbook", "-i", "inventory", "site.yml", "--limit", host,
                         "-c", "local", "-e", "strategy_name=" + ("append" if choice == 1 else "copy"))
        recap = report.splitlines()[-1]
        print(recap, flush=True)
        check(re.search(rf"^{host}\s+:.*changed={1-attempt}\s", recap),
              "Expect one change, then zero changes per host.")
        check(execute("cat", "/tmp/task.conf") == "release=stable", "Inspect the deployed file.")
