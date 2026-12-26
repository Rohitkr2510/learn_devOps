# PROJECT.md

## Mission

Make `learn_devOps` the easiest, safest, most practical **zero-to-advanced DevOps repository** on GitHub — where a complete beginner learns by **building, breaking, fixing, and verifying** one evolving real application at **\$0 cost**.

## Core Decisions (Locked)

| Decision | Choice | Why |
| :--- | :--- | :--- |
| Repository | `https://github.com/Rohitkr2510/learn_devOps` (public) | Open learning, free CodeRabbit OSS reviews, free GitHub Actions minutes |
| Sample App Stack | Python 3.12 + FastAPI | Minimal boilerplate; easiest code for absolute beginners to read |
| Cloud & Infra Default | **100% local \$0** (Docker, Kind, LocalStack) | Zero credit card required, zero surprise cloud bills |
| PR Review Layer | Deterministic CI + CodeRabbit (`.coderabbit.yaml`) | Fast, exact checks first; free OSS AI review on every PR |
| Scheduled AI Reviewer | `google-github-actions/run-gemini-cli` (`GEMINI_API_KEY`) — added in Phase 4 | Weekly freshness & beginner-clarity checks opening focused PRs/Issues |
| External Skills Policy | Manifest + install guides + curated `AWESOME-INDEX.md` | Avoids prompt-injection risks, license violations, and context bloat |
| Authoring Mode | AI creates each task/file; learner runs commands & shares output (`devops-tutor`) | Fast hands-on learning by running, inspecting, and verifying every step |

## Target Learner

Someone who:

- Has **never** used Docker, Kubernetes, Terraform, CI/CD, or Linux admin commands.
- May be on Windows (WSL2), macOS, Linux, or using only a browser (GitHub Codespaces).
- Needs every acronym explained the first time it appears, every command copy-pasteable, and every expected output shown.

## Non-Goals

- **No** mandatory paid cloud accounts.
- **No** unverified walls of AI-generated markdown dumped without running the labs.
- **No** bundling unvetted third-party agent scripts directly into the repository.
- **No** direct commits to `main` from automated bots or AI agents.
