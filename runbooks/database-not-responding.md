---
title: The inventory database is down
service: inventory
status: active
updated: 2026-09-24
---

## Symptoms

- inventory logs `server closed the connection unexpectedly`, and then `Could not connect to the database` again and again.
- `db_requests_waiting` grows, and 30 seconds later inventory logs `PoolTimeout`.
- There is no recent deployment of inventory.

## What to do

1. Ask the data platform team to take a snapshot of the disk **before** anything else. It is needed to find out why the database stopped.
2. Start the database again.
3. Wait for inventory to reconnect. It does it on its own in less than a minute.
4. Ask the warehouse team to compare the stock of the last 10 orders.

## What not to do

- Do not start the database without the snapshot. Starting it deletes the traces of the failure.
- Do not roll back or restart inventory. It is waiting for the database and works again as soon as it is back.

## Who to contact

The data platform team, by phone and not by chat: the number is in the on-call calendar. They are the only ones with access to the database server.
