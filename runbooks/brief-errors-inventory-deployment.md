---
title: Brief errors while inventory is being deployed
service: checkout
status: active
updated: 2026-11-20
---

## Symptoms

- checkout logs `Could not connect to inventory` and returns 502.
- The errors last one or two seconds and match a deployment of inventory.
- After that, the purchases work again without doing anything.

These errors are expected: inventory has a single copy, and nobody answers while it restarts. If other errors start later, investigate them separately.

## What to do

1. Check that the errors have stopped. If they last more than ten seconds, this is another problem.
2. Write down the number of failed purchases in the deployment ticket.
3. If there were more than 50, tell the inventory team to deploy at a quieter time.

## What not to do

- Do not roll back inventory because of these errors. The rollback is another deployment and causes them again.
- Do not open an incident. The agreement with the web team accepts up to 50 failed purchases per deployment.

## Who to contact

The inventory team, in `#inventory-oncall`, only if there were more than 50 failed purchases.
