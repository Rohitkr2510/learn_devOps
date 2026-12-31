# Git Interview Questions

Questions: 6 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Merge vs rebase, conflict resolve?

- **Company:** Datazip · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Merge preserves history commit, rebase linear rewrite; never rebase shared.
- **Deep dive / follow-up:** Resolve test, rerere.
- **Rohit honest angle:** Daily Git.
- **Source:** <https://www.geeksforgeeks.org/interview-experiences/datazip-inc-interview-experience-on-campus/>

## 2. Git branching strategy release?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Trunk/main short branches PR checks, release tag, hotfix cherry-pick.
- **Deep dive / follow-up:** GitFlow overhead.
- **Rohit honest angle:** 1000 repos templates.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 3. Undo commit pushed?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Revert public, reset private, reflog recovery.
- **Deep dive / follow-up:** Force push danger protected branch.
- **Rohit honest angle:** Safety.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 4. Cherry-pick vs merge?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Pick single commit vs integrate branch history.
- **Deep dive / follow-up:** Hotfix to release.
- **Rohit honest angle:** Release work.
- **Source:** <https://sottena.com/interview-questions/devops/>

## 5. PR quality gates branch protection?

- **Company:** Amazon · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Reviews, CI status, CODEOWNERS, signed commits, no direct main.
- **Deep dive / follow-up:** CODEOWNERS platform team.
- **Rohit honest angle:** Shared library governance.
- **Source:** <https://knok.work/blog/amazon-devops-engineer-interview.html>

## 6. GitOps ArgoCD how works?

- **Company:** Generic DevOps · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Git desired state, Argo syncs cluster, drift self-heal, PR approval audit.
- **Deep dive / follow-up:** Secrets external, app of apps.
- **Rohit honest angle:** Learning, Jenkins current.
- **Source:** <https://sottena.com/interview-questions/devops/>
