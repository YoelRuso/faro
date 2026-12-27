---
title: The nightly reports use up the database connections
service: inventory
status: active
updated: 2026-10-15
---

## Symptoms

- `db_requests_waiting` in inventory grows between 22:00 and 23:00 UTC, while the reports run.
- inventory logs `FATAL: sorry, too many clients already`.
- There is no recent deployment. The queue goes away by itself when the reports end.

## What to do

1. Check that the time matches the reports. Outside that hour, this is another problem.
2. Ask the data platform team to stop the sales report first. It uses 18 of the 30 connections of the reports.
3. Check that `db_requests_waiting` goes back to 0.
4. Ask them to run the sales report again after 02:00 UTC.

## What not to do

- Do not stop the tax report. It has a legal deadline and cannot be run twice on the same day.
- Do not roll back inventory. Its settings have not changed.

## Who to contact

The data platform team, in `#data-platform`. The finance team must know about any report that is delayed.
