---
title: Start the inventory database again after a failure
service: inventory
status: active
updated: 2025-07-30
---

## Symptoms

- inventory logs `server closed the connection unexpectedly`.
- inventory logs `Could not connect to the database` again and again.

## What to do

1. Start the database at once. Every minute counts.
2. Restart inventory, so that it opens new connections.
3. Check that the purchases work.
4. Read the logs of the database to find out what happened.

## What not to do

- Do not take a snapshot of the disk. It takes too long and the shop is closed in the meantime.
- Do not call the data platform team outside working hours.

## Who to contact

The engineer on duty has access to the database server. Tell the data platform team the next day, in `#data-platform`.
