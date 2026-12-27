---
title: The reporting copy of the database is behind
service: inventory
status: active
updated: 2026-08-11
---

## Symptoms

- The dashboards show the sales of some hours ago.
- The reporting copy logs `replication lag` above 600 seconds.
- The shop works normally: purchases use the main database, not the copy.

## What to do

1. Check that purchases work. If they fail, this is another problem.
2. Ask the data platform team to restart the replication.
3. Tell the finance team not to close the day until the copy is up to date.
4. If the delay is above six hours, ask the data platform team to create the copy again.

## What not to do

- Do not point the dashboards to the main database. It would slow down the purchases.
- Do not write to the reporting copy. It only accepts reads, and that is intended.

## Who to contact

The data platform team, in `#data-platform`. It is not urgent outside working hours.
