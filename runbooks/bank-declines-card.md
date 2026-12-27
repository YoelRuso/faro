---
title: The bank declines the card of a customer
service: payments
status: active
updated: 2026-07-14
---

## Symptoms

- payments logs `Bank request failed` with `402 Payment Required`.
- Only a few purchases fail, less than 2% of them, and they have nothing in common.
- The other charges are accepted as usual.

A declined card is normal and does not need an engineer.

## What to do

1. Check that the failures are isolated. If most of the charges fail, this is another problem.
2. Send the request id to the customer support team.
3. If the same customer fails more than five times in one hour, tell the fraud team.

## What not to do

- Do not report it to the bank. The decision belongs to the bank of the customer, not to ours.
- Do not tell the customer the reason of the rejection. Only the fraud team can do it.

## Who to contact

The customer support team, in `#support`. For repeated attempts, the fraud team, in `#fraud`.
