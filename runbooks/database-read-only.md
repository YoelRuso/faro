---
title: The inventory database only accepts reads
service: inventory
status: active
updated: 2026-12-10
---

## Symptoms

- inventory logs `cannot execute UPDATE in a read-only transaction`.
- Every reservation fails with a 500 and at the usual speed. There are no connection errors.
- It affects every product, and there is no recent deployment.

## What to do

1. Check the maintenance calendar. The data platform team turns on read-only mode before moving the database, and sometimes it is not turned off afterwards.
2. Ask the data platform team to confirm that no move is in progress.
3. Once they confirm it, ask them to turn off read-only mode, so that the database accepts writes again.
4. Check that inventory returns 200 again. It does not need a restart.

## What not to do

- Do not turn off read-only mode during a move. The changes made in the meantime would be lost.
- Do not restart the database. The setting is saved, so it starts in read-only mode again.

## Who to contact

The data platform team, in `#data-platform`. Turning off read-only mode needs the approval of two of its members.
