---
title: The bank limits our requests
service: payments
status: active
updated: 2026-09-30
---

## Symptoms

- payments logs `Bank request failed` with `429 Too Many Requests`.
- Only part of the charges fail. The rest are accepted at the usual speed.
- It happens when there are more than 40 charges per second, for example during a sale.

## What to do

1. Check the number of requests of payments. Below 40 per second, ask the bank why it is limiting us.
2. Ask the web team to turn on the waiting room of the shop.
3. If the sale lasts more than one hour, ask the bank for a temporary increase. They need two hours of notice.

## What not to do

- Do not retry the failed charges at once. Every retry also counts towards the limit.
- Do not open a priority 1 case. The bank is working as agreed in the contract.

## Who to contact

The payments team, in `#payments-oncall`. The marketing team must share the calendar of sales with them.
