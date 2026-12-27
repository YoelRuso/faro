---
title: Turn off the read-only mode of the database
service: inventory
status: deprecated
updated: 2025-08-26
---

## Symptoms

- inventory logs `cannot execute UPDATE in a read-only transaction`.
- Every reservation fails with a 500.

## What to do

1. Connect to the inventory database with the emergency user.
2. Turn off read-only mode at once. No confirmation is needed.
3. Restart the database, so that the change takes effect.
4. Tell the data platform team the next working day.

## What not to do

- Do not wait for the data platform team. Every minute without sales is expensive.
- Do not check the maintenance calendar. The moves of the database are done with the shop closed.

## Who to contact

Nobody during the incident. Afterwards, the data platform team, in `#data-platform`.
