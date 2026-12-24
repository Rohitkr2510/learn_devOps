# The DevOps Mental Model (Zero Jargon)

Imagine running a **small neighborhood pizza shop**. DevOps is just how you go from "I wrote a new recipe" to "customers get hot pizza every night without the kitchen catching fire."

| Pizza Shop Analogy | Real DevOps Tool | Module |
| :--- | :--- | :--- |
| Running the kitchen & ovens | **Linux & Bash** | 01 |
| Master recipe book with change history | **Git & GitHub** | 02 |
| Phone line, street address & front counter | **Networking, DNS, HTTP & Nginx** | 03 |
| Standardized delivery box that works anywhere | **Docker & Containers** | 04 |
| Automatic taste-test & assembly line | **CI/CD (GitHub Actions)** | 05 |
| Blueprint that builds a whole kitchen from text | **Terraform (IaC)** | 06 |
| Keys, rooms & storage inside the building | **Cloud Fundamentals (LocalStack)** | 07 |
| Kitchen manager hiring extra chefs automatically | **Kubernetes (Kind)** | 08 |
| Franchise kit & auto-updating recipe sync | **Helm & Argo CD (GitOps)** | 09 |
| Thermometers, timers & fire alarms | **Observability & SRE** | 10 |
| Health inspector, locks & sealed ingredients | **DevSecOps & Supply Chain** | 11 |
| Opening a real shop & handling Friday rush | **Capstone Platform** | 12 |

## The Golden Loop

```text
Plan -> Code -> Build -> Test -> Package -> Deploy -> Watch -> Improve
  ^                                                               |
  +---------------------------------------------------------------+
```

You never have to memorize every tool on Day 1. Every tool solves **one concrete pain point** you will feel firsthand right before we introduce it!
