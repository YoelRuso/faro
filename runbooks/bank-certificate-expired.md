---
title: The certificate of the bank has expired
service: payments
status: active
updated: 2026-11-05
---

## Symptoms

- payments logs `Bank request failed` with `CERTIFICATE_VERIFY_FAILED`.
- Every charge fails at once, and it starts at an exact hour, usually 00:00 UTC.
- There is no recent deployment of payments.

## What to do

1. Check the expiry date of the certificate in the partner portal of the bank.
2. If the bank has already published a new one, ask the security team to install it.
3. If not, open a **priority 1** case with the bank.
4. Check that `Bank accepted the charge` appears again in the logs.

## What not to do

- Do not turn off the verification of certificates, not even for a few minutes. It breaks our card security agreement.
- Do not roll back payments. The older versions use the same certificate.

## Who to contact

The security team, in `#security-oncall`. They keep the certificates of every partner.
