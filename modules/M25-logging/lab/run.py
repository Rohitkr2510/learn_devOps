from __main__ import check, PROJECT

from scripts.observability import incident

report = incident(PROJECT)
check(set(report["logs"]) == {"proxy", "api"} and len(report["trace_id"]) == 32, "Find both events.")
check(choice == 3, "The path and timestamps can match unrelated requests.")
