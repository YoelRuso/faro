---
title: The bank takes too long to answer
service: payments
status: active
updated: 2026-10-07
---

## Symptoms

- payments logs `Bank accepted the charge` with a `duration_ms` far above the usual 100 ms.
- checkout returns 504 because payments does not answer within 5 seconds.
- payments shows no errors: the charges are accepted, only late.

## What to do

1. Find the time when `duration_ms` went up, and note three request ids from after it.
2. Report it to the bank as a **priority 2** case. They reject cases without request ids.
3. Ask the finance team to pause the automatic refunds until the bank recovers.
4. When it recovers, send finance the time range. They review the charges one by one.

## What not to do

- Do not ask customers to try again. The bank does accept the late charges, so they would pay twice.
- Do not raise the 5-second limit of checkout. It was agreed with the web team.

## Who to contact

The bank partner desk, through the payments team in `#payments-oncall`. Only the payments team can open cases with the bank.
