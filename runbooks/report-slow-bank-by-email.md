---
title: Report a slow bank
service: payments
status: active
updated: 2025-06-17
---

## Symptoms

- payments logs `Bank accepted the charge`, but the `duration_ms` is much higher than usual.
- checkout returns 504 while it waits for payments.

## What to do

1. Send an email to the bank with the time when it started. Request ids are not needed.
2. Mark it as **priority 3**. The bank answers on the next working day.
3. Write a message to the customers, asking them to try again after an hour.
4. Check the logs again the next day.

## What not to do

- Do not call the bank. The phone is only for complete failures.
- Do not stop the refunds. They use another system of the bank.

## Who to contact

The general mailbox of the bank. Any engineer on duty can write to it.
