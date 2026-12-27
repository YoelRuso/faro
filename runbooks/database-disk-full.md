---
title: The disk of the inventory database is full
service: inventory
status: active
updated: 2026-12-04
---

## Symptoms

- inventory logs `could not extend file` and `No space left on device`.
- At first only some reservations fail. The number grows over several minutes.
- The data platform team receives a warning when the disk reaches 85%.

## What to do

1. Ask the data platform team to confirm the free space on the disk.
2. Ask them to delete the temporary files of the reports, which are usually the largest.
3. If that is not enough, ask them to make the disk bigger. It takes about 20 minutes and does not stop the shop.
4. Check that the reservations work again.

## What not to do

- Do not delete the `pg_wal` folder. The database would not start again.
- Do not make the disk bigger than 500 GB without asking finance. The price goes up to the next level.

## Who to contact

The data platform team, in `#data-platform`. They are the only ones with access to the disk.
