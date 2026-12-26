# Python health monitoring

A monitor makes a bounded request and reports an exit code to automation. Zero signals success. A timeout keeps a stalled service from blocking the next check.

**Wait** · `socket timeout`

A local listener delays its reply past the deadline.

**Signal** · `exit 1`

Automation can detect failure without parsing a sentence.

**Retry** · `exit 0`

A fresh probe receives ready before its deadline.

## Interview practice

Which code usually signals success?

What happens when a monitor always returns zero?

Report each outcome independently so an alert can open and close.
