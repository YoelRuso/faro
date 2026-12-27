---
title: Payments cannot find the bank address
service: payments
status: active
updated: 2026-12-02
---

## Symptoms

- payments logs `Bank request failed` with `Name or service not known`.
- Every charge fails at once, without any wait.
- It starts right after a deployment of payments.

This message means that the address does not exist. The bank never received the request, so it is not a problem of the bank.

## What to do

1. Roll back payments to the previous version.
2. Check that `Bank accepted the charge` appears again in the logs.
3. Ask the payments team to compare the bank address of the new version with the one in the vault, under `payments/bank-url`.

## What not to do

- Do not open a case with the bank. False alarms count against our yearly limit of five.
- Do not correct the address by hand in production. The next deployment would overwrite it.

## Who to contact

The payments team, in `#payments-oncall`. The security team must approve any change of the address in the vault.
