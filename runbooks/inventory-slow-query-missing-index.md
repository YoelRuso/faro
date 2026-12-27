---
title: Inventory is slow because a query has no index
service: inventory
status: active
updated: 2026-08-20
---

## Symptoms

- `p95_ms` in inventory rises little by little over several days, from about 200 ms to more than 1,000 ms.
- `db_requests_waiting` may grow at the busiest times, but inventory logs no errors.
- At the worst moments, checkout returns some 504 errors.

## What to do

1. Compare `p95_ms` in inventory with the value of a week ago. If it has not changed, this is another problem.
2. Ask the data platform team for the list of slow queries.
3. Ask the inventory team to prepare the missing index.
4. Create the index on a Tuesday or a Thursday, before 07:00 UTC.

## What not to do

- Do not create the index during the day. It blocks the reservations for several minutes.
- Do not increase the number of connections. More queries at once make the database even slower.

## Who to contact

The inventory team, in `#inventory-oncall`. The data platform team must review every new index.
