# Practice sequence

## Guided

**Wait** · `socket timeout`

A local listener delays its reply past the deadline.

**Signal** · `exit 1`

Automation can detect failure without parsing a sentence.

**Retry** · `exit 0`

A fresh probe receives ready before its deadline.

## Independent

A slow probe times out, then a second probe succeeds. Which exit codes let automation notice recovery?

1. 1 then 0
2. 0 then 0
3. 1 then 1

## Advanced

Test a reply that arrives just beyond the deadline.
