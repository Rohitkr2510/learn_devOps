from __main__ import check, PROJECT

from scripts.observability import incident

report = incident(PROJECT)
check(report["panels"] == 3 and report["alert"] == ["firing", "cleared"], "Check Grafana and Prometheus.")
check(choice == 2, "Check the scrape together with the alert condition.")
