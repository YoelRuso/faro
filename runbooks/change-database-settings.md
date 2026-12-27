---
title: Change the settings of a database
service: general
status: active
updated: 2026-10-19
---

## When to use it

When a service needs a different database setting, such as the number of connections or the time limits.

## What to do

1. Write a ticket with the current value, the new one and the reason.
2. Ask the data platform team to review it. They need two working days.
3. Try the change in the test environment for one day.
4. Deploy it on its own, without any other change.

## What not to do

- Do not change a setting during an incident without the data platform team.
- Do not go above 60 connections in total, adding up every service.

## Who to contact

The data platform team, in `#data-platform`.
