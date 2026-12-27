# Incident practice

An incident is a disruption that affects users. Start with **INC-001**, a high-priority outage. After a Docker Compose deployment, every task request returns Hypertext Transfer Protocol (HTTP) status 502 Bad Gateway. The proxy, which forwards requests to the application programming interface (API), cannot reach its destination. You have 20 minutes to restore access and prove the three practice records survived.

## First response

Open **Incidents** in the [dashboard](../00-start-here/07-dashboard.md) or use Bash at the repository root. On Windows open Ubuntu in Windows Subsystem for Linux (WSL). On Linux and macOS use Bash directly.

```bash
./devops incident list
./devops incident play INC-001
```

Expect 120 entries followed by a practice prompt. This terminal accepts only the exercise commands. Keep personal data and credentials out of notes.

1. State who is affected and which work is blocked. Type `metrics`. Six failed probes suggest a sustained outage.
2. Type `logs` and locate the failed connection. Compare `config` with `history`, the last stable deployment. Use `hint` if stuck.
3. Read `actions`. Type `respond` and enter the affected setting names separated by spaces. Choose which settings to restore from history.
4. Enter `y` to request verification. Expect six OK probes and `intact` set to true after a successful response. A single good request can hide an intermittent fault.
5. Explain why the failure reached users and how you would catch it before release. Terminal notes last for this run. The dashboard stores attempts and notes locally and displays the latest response.

## Practice progression

| Exercise | Challenge |
| --- | --- |
| INC-001 through INC-010 | Use hints to connect logs to settings |
| INC-011 through INC-115 | Diagnose unfamiliar symptoms without hints |
| INC-116 | Resolve two related failures and retest after fixing only one |
| INC-007 and INC-089 | Compare the third and sixth probes with the rest |
| INC-120 | Within 20 minutes, explain whether customers can trust recovered task data and how you would confirm it |

Timing is a practice target. Retry without a penalty. Each attempt starts with a fresh SQLite database and a stable configuration. The simulator changes one or more settings. Its six probes compare current and stable values using the [first 60](../scripts/incidents/cases-1.json) and [remaining 60](../scripts/incidents/cases-2.json) case definitions. Logs and service symptoms are modeled. Record comparisons use the actual local database. No cluster or external service is changed.

## Score out of 100

| Evidence | Points |
| --- | ---: |
| Identify exactly the affected settings | 20 |
| Restore passing probes | 30 |
| Preserve all saved records | 15 |
| Request verification and pass both checks | 15 |
| Explain the cause with log evidence and describe customer impact | 5 + 5 |
| Propose a preventive change and a test that would catch recurrence | 5 + 5 |

The first four checks are automatic. Review the final two rows yourself or with a partner. For example, “restart it” earns no prevention credit. Naming a pre-release routing check earns five. Explaining how it would reject the broken deployment earns five more.

## Rehearse and clean up

```bash
./devops incident replay all
./devops incident replay all --interrupt
```

Expect `[PASS] 120 simulations recovered` and `[PASS] 120 interruptions cleaned`. The second run raises a controlled interruption just after injection and checks that each temporary folder disappears. Substitute one case number for `all` to inspect one sequence.

## Live Docker rehearsal

Start Docker and run the first command once online. Expect `[PASS] Offline images ready`. The next two commands use cached images.

```bash
./devops prepare-offline
./devops incident live INC-001
./devops incident live INC-001 --interrupt
```

A private Compose project stores one task, points the proxy to a closed port and checks three 502 responses. The first run restores the route and checks the same task three times. The second deliberately stops after injection. Both should print `[PASS] INC-001 cleanup verified` after checking for leftover containers, networks and volumes. A forced machine shutdown can bypass cleanup. If Docker is unavailable, restart it before retrying.
