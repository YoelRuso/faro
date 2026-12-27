---
title: Inventory runs out of database connections
service: inventory
status: active
updated: 2026-11-18
---

## Symptoms

- `db_requests_waiting` in inventory keeps growing instead of going back to 0.
- inventory still answers 200, but later and later. checkout gives up first and returns 504.
- After a while, inventory logs `PoolTimeout`.
- It usually starts right after a deployment of inventory that changes its database settings.

## What to do

1. Compare the start of the queue with the last deployment of inventory.
2. If they match, roll back inventory to the previous version.
3. Check that `db_requests_waiting` goes back to 0. It takes about two minutes.
4. Open a ticket for the inventory team with the version you rolled back.

## What not to do

- Do not raise the pool above 20 connections. The database accepts 60 in total and the nightly reports need 30 of them.
- Do not restart inventory without rolling back. The queue disappears and comes back within minutes.

## Who to contact

The inventory team, in `#inventory-oncall`. If you need more than 20 connections, the data platform team has to approve it.
