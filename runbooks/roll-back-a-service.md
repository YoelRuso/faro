---
title: Roll back a service
service: general
status: active
updated: 2026-11-10
---

## When to use it

When a new version causes errors and the previous one worked.

## What to do

1. Check that the errors start after the deployment, and that they come from that service.
2. Announce it in `#deployments`. A rollback does not need approval.
3. Deploy the previous version with the option `--rollback`.
4. Check that the errors stop, and tell the team that owns the service.

## What not to do

- Do not roll back more than one version without asking the owners.
- Do not deploy the failed version again until its report is finished.

## Who to contact

The team that owns the service. The platform team, in `#platform`, if the rollback fails.
