# Datazip DevOps Interview Experience

Questions: 3 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. chmod 755 and chown meaning?

- **Company:** Datazip · **Round:** Online test · **Module:** linux · **Verified source:** yes
- **60–90s answer:** Owner rwx, group/others rx. chown changes owner/group.
- **Deep dive / follow-up:** umask, ACL, least privilege, never 777 in prod.
- **Rohit honest angle:** Basic, answer confidently.
- **Source:** <https://www.geeksforgeeks.org/interview-experiences/datazip-inc-interview-experience-on-campus/>

## 2. Docker volume vs bind mount?

- **Company:** Datazip · **Round:** Assignment · **Module:** docker · **Verified source:** yes
- **60–90s answer:** Volume managed by Docker, bind host path; tmpfs memory.
- **Deep dive / follow-up:** Backup, permissions, stateful data.
- **Rohit honest angle:** Postgres capstone.
- **Source:** <https://www.geeksforgeeks.org/interview-experiences/datazip-inc-interview-experience-on-campus/>

## 3. Merge vs rebase, conflict resolve?

- **Company:** Datazip · **Round:** Technical · **Module:** git · **Verified source:** yes
- **60–90s answer:** Merge preserves history commit, rebase linear rewrite; never rebase shared.
- **Deep dive / follow-up:** Resolve test, rerere.
- **Rohit honest angle:** Daily Git.
- **Source:** <https://www.geeksforgeeks.org/interview-experiences/datazip-inc-interview-experience-on-campus/>
