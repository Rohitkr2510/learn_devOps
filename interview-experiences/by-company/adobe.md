# Adobe DevOps Interview Experience

Questions: 1 · Accessed: 2027-01-01 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. What actually happens when you run a command in a terminal?

- **Company:** Adobe · **Round:** Technical (Noida SRE, 2021 report) · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** The shell parses the line, expands variables and globs, checks aliases, functions and builtins, then searches PATH directories in order for an executable. It forks a child, sets up redirections and pipes, execs the program, and the parent waits and reports the exit code. PATH can be set per user in ~/.bashrc or ~/.profile, or for all users in /etc/profile or /etc/environment depending on shell and login type.
- **Deep dive / follow-up:** Exec vs fork, exit codes in pipelines and pipefail, hash caching of command paths.
- **Rohit honest angle:** Daily Linux shell work; explain plainly, this is a fundamentals-depth question.
- **Source:** <https://www.jointaro.com/interviews/companies/adobe/experiences/site-reliability-engineer-noida-august-1-2021-no-offer-positive-e170c548/>
