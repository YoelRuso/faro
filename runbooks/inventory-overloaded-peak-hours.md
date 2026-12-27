---
title: Inventory cannot keep up at peak hours
service: inventory
status: active
updated: 2026-12-15
---

## Symptoms

- checkout logs `inventory did not respond within 5 s` and returns 504.
- The number of requests is at least three times the usual one, for example on Black Friday.
- `p95_ms` in inventory goes above 5,000 ms, and `db_requests_waiting` grows.

## What to do

1. Compare the number of requests with that of the previous day. If it is similar, this is another problem.
2. Ask the web team to turn on the waiting room of the shop.
3. Ask the marketing team to delay the next campaign email.
4. Turn off the waiting room when `p95_ms` has been below 500 ms for 15 minutes.

## What not to do

- Do not add a second copy of inventory. The stock count does not support it yet.
- Do not raise the time limit of checkout. The queue would get longer.

## Who to contact

The web team, in `#web-oncall`, for the waiting room. The inventory team, in `#inventory-oncall`, for everything else.
