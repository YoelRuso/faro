---
title: Charges rejected because of the currency
service: payments
status: active
updated: 2026-06-22
---

## Symptoms

- payments logs `Charge rejected: invalid amount`, and the line has a `currency` other than `EUR`.
- Only the purchases from the international shop fail.
- The amounts themselves are normal: above zero and similar to those of other purchases.

## What to do

1. Check the `currency` field of the rejected charges. If the lines do not have it, this is another problem.
2. Ask the web team to hide the currency selector of the international shop.
3. Ask the finance team for the list of currencies in the contract with the bank.
4. Send the rejected purchases to customer support, so they can offer to pay in euros.

## What not to do

- Do not convert the amounts by hand. Finance publishes the official rate once a day.
- Do not remove the validation of payments. The bank fines us for every charge in another currency.

## Who to contact

The finance team, in `#finance-tech`, and the web team, in `#web-oncall`.
