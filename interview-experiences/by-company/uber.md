# Uber DevOps Interview Experience

Questions: 1 · Accessed: 2027-01-02 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Rollback or forward-fix during an incident: how do you decide?

- **Company:** Uber · **Round:** Bar raiser (reported pattern) · **Module:** hr-behavioral · **Verified source:** no — unverified/aggregated
- **60–90s answer:** I compare time to restore and risk, not habit. If the bad change is identified and the previous version is known good, rollback is usually fastest and its behaviour is already proven. A forward fix wins only when rollback itself is dangerous, for example an incompatible data migration, or the fix is tiny, tested and quicker than reverting. I state the blast radius, what users see now, and how we will verify recovery, then communicate the decision and revisit it if restoration stalls.
- **Deep dive / follow-up:** Quantifying error budget burn, feature flags as a third option, and writing the post-incident timeline.
- **Rohit honest angle:** 50+ incident releases he helped deploy give him real release judgement; use his own incident, not an invented Uber-scale story.
- **Source:** <https://devopsnetwork.in/interview-experiences/uber/uber-site-reliability-engineer-mar-2026-mt9l9j3x-tff8>
