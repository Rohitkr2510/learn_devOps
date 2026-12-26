from __main__ import check, LAB, PROJECT

from pathlib import Path
from scripts.delivery import machine, TOFU

execute = machine(PROJECT, TOFU, "planner", LAB / "main.tf")
execute("tofu", "init", "-input=false")
execute("tofu", "apply", "-auto-approve", "-var=replicas=1")
print("Override", execute("cat", "inventory"))
plan = execute("tofu", "plan", "-out=repair", "-detailed-exitcode", ok=False)
check(plan.returncode == 2, "The default configuration should propose a repair.")
print("Repair proposed (exit 2)")
if choice == 1:
    execute("tofu", "apply", "repair")
elif choice == 2:
    execute("tofu", "apply", "-auto-approve", "-var=replicas=1")
again = execute("tofu", "plan", "-detailed-exitcode", ok=False)
hosts = execute("cat", "inventory").splitlines()
print("Inventory", hosts, "Final plan exit", again.returncode)
check(again.returncode == 0 and hosts == ["web1", "web2"], "Apply the repair and inspect both names.")
artifacts["inventory"] = Path.cwd() / "inventory"
artifacts["inventory"].write_text("\n".join(hosts) + "\n")
