---
title: The bank rejects every charge with a 503
service: payments
status: active
updated: 2026-10-29
---

## Symptoms

- payments logs `Bank request failed` with `503 Service Unavailable`.
- The errors come back at once, not after a long wait.
- inventory keeps reserving units normally, and there is no recent deployment.

## What to do

1. Report it to the bank as a **priority 1** case. They must answer within 15 minutes.
2. Ask the web team to turn on the "payments unavailable" banner.
3. Every 30 minutes, ask the warehouse team to release the units reserved by the failed purchases. They are not released on their own.
4. When the bank recovers, turn off the banner and close the case.

## What not to do

- Do not roll back payments or inventory. Neither of them has changed.
- Do not switch to the backup bank. The contract ended in August 2026.

## Who to contact

The bank partner desk, through the payments team in `#payments-oncall`. If the bank does not answer in 15 minutes, call the finance manager on duty.
