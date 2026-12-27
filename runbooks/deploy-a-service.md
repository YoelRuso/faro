---
title: Deploy a service
service: general
status: active
updated: 2026-11-10
---

## When to use it

When a change has been reviewed and is ready for production.

## What to do

1. Check that the date is not in the calendar of days without deployments.
2. Announce the service and the version in `#deployments`.
3. Deploy, and watch the errors and the latency for 15 minutes.
4. Write the result in the same thread.

## What not to do

- Do not deploy two services at the same time. If something fails, you would not know which one it was.
- Do not deploy after 16:00 UTC, except to fix an incident.

## Who to contact

The team that owns the service. For problems with the tool, the platform team, in `#platform`.
