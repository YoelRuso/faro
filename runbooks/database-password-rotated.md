---
title: Inventory uses an old database password
service: inventory
status: active
updated: 2026-11-12
---

## Symptoms

- inventory logs `Could not connect to the database` together with `password authentication failed`.
- The open connections keep working for a while, so the failures appear little by little.
- It happens on the first Monday of the month, when the passwords change.

## What to do

1. Look for `password authentication failed`. Without it, this is another problem.
2. Ask the security team whether the password changed today.
3. Ask the inventory team to restart inventory. It reads the new password when it starts.
4. Check that no other service uses the old password.

## What not to do

- Do not send the password by chat, not even to the security team.
- Do not go back to the old password. It is cancelled for good after one hour.

## Who to contact

The security team, in `#security-oncall`. They keep the calendar of password changes.
