---
title: Charges rejected because the amount has decimals
service: payments
status: active
updated: 2026-09-03
---

## Symptoms

- payments logs `Charge rejected: invalid amount`, and `amount_cents` has decimals, such as `1999.5`.
- Only the purchases with a percentage discount fail.
- The other purchases are charged normally.

## What to do

1. Look at `amount_cents` in the rejected charges. If they are whole numbers, this is another problem.
2. Ask the marketing team which discount code started that day.
3. Ask them to pause that code. It takes effect in five minutes.
4. Tell the checkout team, so that they round the amount after the discount.

## What not to do

- Do not round the amounts in payments. The receipt would not match the charge.
- Do not cancel the discount codes that are already in use. Marketing has to replace them first.

## Who to contact

The marketing team, in `#marketing-ops`, and the checkout team, in `#checkout-oncall`.
