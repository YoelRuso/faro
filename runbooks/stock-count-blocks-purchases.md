---
title: The stock count blocks the purchases
service: inventory
status: deprecated
updated: 2025-05-13
---

## Symptoms

- inventory logs `Stock count started` and the purchases of a product begin to fail.
- inventory logs `canceling statement due to lock timeout`.
- The count does not finish.

## What to do

1. Ask the data platform team to restart the database. It releases every lock.
2. Wait until inventory connects again.
3. Start the stock count again at once, so that the report is ready the same day.

## What not to do

- Do not stop the stock count by hand. The units already counted would be lost.
- Do not wait for it to finish. It never does.

## Who to contact

The data platform team, in `#data-platform`.
