# Microsoft SRE DevOps Interview Experience

Questions: 5 · Accessed: 2026-12-31 · Answers are original paraphrases in Rohit's voice. Unverified = aggregated/social source, treat as pattern not proof.

## 1. Process vs thread, zombie process?

- **Company:** Microsoft SRE · **Round:** Technical · **Module:** linux · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Process isolated memory, threads share; zombie exited but parent not waited.
- **Deep dive / follow-up:** Fork/exec, container PID1 reaping.
- **Rohit honest angle:** Docker PID1 angle.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 2. Four golden signals?

- **Company:** Microsoft SRE · **Round:** SRE · **Module:** observability · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Latency traffic errors saturation.
- **Deep dive / follow-up:** USE/RED methods.
- **Rohit honest angle:** Dashboard design.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 3. TCP vs UDP, handshake?

- **Company:** Microsoft SRE · **Round:** Technical · **Module:** networking · **Verified source:** no — unverified/aggregated
- **60–90s answer:** TCP reliable ordered SYN SYNACK ACK, UDP low latency no guarantee.
- **Deep dive / follow-up:** TLS on top, QUIC UDP.
- **Rohit honest angle:** Basics.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 4. Idempotent script design?

- **Company:** Microsoft SRE · **Round:** Technical · **Module:** python-scripting · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Check state before act, unique keys, retry backoff, safe rerun.
- **Deep dive / follow-up:** API POST idempotency key.
- **Rohit honest angle:** Pipeline rerun.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>

## 5. Mistake you made and learned?

- **Company:** Microsoft SRE · **Round:** Behavioral · **Module:** hr-behavioral · **Verified source:** no — unverified/aggregated
- **60–90s answer:** Own quickly, impact, fix, guardrail automation/checklist.
- **Deep dive / follow-up:** Blameless postmortem.
- **Rohit honest angle:** Real small example prepare.
- **Source:** <https://www.hirist.com/blog/top-50-sre-interview-questions-and-answers/>
