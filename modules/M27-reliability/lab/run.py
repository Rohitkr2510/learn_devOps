from __main__ import check, PROJECT

from scripts.observability import incident

report = incident(PROJECT)
budget = report["budget"]
print(f"Good reads {budget['good_percent']}%. Remaining budget {budget['remaining']}.")
check(budget["total"] == 100 and budget["slow"] >= 2, "Count both delayed reads in the full window.")
check(choice == 2 and budget["decision"] == "hold", "Include the incident even after the alert clears.")
print("Hold optional changes. Record the lookup delay, mitigation and follow-up owner.")
