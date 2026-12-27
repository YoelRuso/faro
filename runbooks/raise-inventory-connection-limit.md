---
title: Raise the limit of database connections of inventory
service: inventory
status: active
updated: 2025-09-02
---

## Symptoms

- `db_requests_waiting` in inventory grows and does not go back to 0.
- checkout returns 504 while it waits for inventory.
- inventory logs `PoolTimeout`.

## What to do

1. Raise `DB_MAX_CONNECTIONS` to 40 in the settings of inventory.
2. Deploy inventory with the new value.
3. Check that `db_requests_waiting` goes back to 0.
4. If it does not, raise the value to 50.

## What not to do

- Do not roll back inventory. The new versions need more connections than the old ones.
- Do not ask for approval during an incident. Write it down in the ticket afterwards.

## Who to contact

The inventory team, in `#inventory-oncall`.
