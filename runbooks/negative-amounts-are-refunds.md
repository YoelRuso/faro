---
title: Rejected charges with a negative amount
service: payments
status: deprecated
updated: 2025-04-09
---

## Symptoms

- payments logs `Charge rejected: invalid amount`, and `amount_cents` is below zero.
- Only some products are affected.

## What to do

1. Ignore the warnings. A negative amount is a refund that the shop sends by mistake as a charge.
2. Once a week, send the list of rejected amounts to the finance team.
3. Finance pays those refunds by hand.

## What not to do

- Do not change the prices of the catalog. They have nothing to do with the refunds.
- Do not open an incident for these warnings.

## Who to contact

The finance team, in `#finance-tech`, every Friday.
