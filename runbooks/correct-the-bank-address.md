---
title: Correct the bank address of payments
service: payments
status: active
updated: 2025-10-08
---

## Symptoms

- payments logs `Bank request failed` with `Name or service not known`.
- It starts after a deployment of payments.

## What to do

1. Copy the right address from the wiki page of the bank.
2. Change `BANK_URL` by hand in the production server of payments.
3. Restart payments.
4. Open a case with the bank, so that they confirm the address.

## What not to do

- Do not roll back payments. The other changes of the new version would be lost.
- Do not wait for the security team. The address is not a secret.

## Who to contact

The payments team, in `#payments-oncall`, and the bank partner desk.
