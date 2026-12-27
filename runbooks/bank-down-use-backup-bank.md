---
title: Switch to the backup bank when the main one is down
service: payments
status: deprecated
updated: 2025-11-04
---

## Symptoms

- payments logs `Bank request failed` with `503 Service Unavailable`.
- Every charge fails at once.
- The problem lasts more than five minutes.

## What to do

1. Ask the payments team to change the bank address to the one of the backup bank.
2. Check that `Bank accepted the charge` appears again in the logs.
3. Tell the finance team the time of the change. The backup bank charges a higher fee.
4. Go back to the main bank the next morning, before 07:00 UTC.

## What not to do

- Do not go back to the main bank during the day. The charges in progress would be lost.
- Do not wait for the answer of the main bank before switching.

## Who to contact

The payments team, in `#payments-oncall`, and the finance team, in `#finance-tech`.
