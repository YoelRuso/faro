---
title: A stock count does not finish and blocks a product
service: inventory
status: active
updated: 2026-11-25
---

## Symptoms

- inventory logs `Stock count started`, but not `Stock count finished`. A normal count takes less than a second.
- inventory logs `canceling statement due to lock timeout`.
- Only the purchases of one product fail. The count locks the products one by one, so the others still work.

## What to do

1. Use the failure rate by product to find out which one is blocked.
2. Stop the stock count. Its lock is released at once.
3. Check that the purchases of that product work again.
4. Tell the warehouse team which product was blocked. They have to count it by hand.

## What not to do

- Do not start the count again before 22:00 UTC. A second failure on the same day blocks the orders to suppliers.
- Do not restart the database or roll back inventory. Neither of them is the cause.

## Who to contact

The warehouse team, in `#warehouse-systems`. They own the stock count, even though it runs inside inventory.
