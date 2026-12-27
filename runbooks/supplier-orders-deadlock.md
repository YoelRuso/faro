---
title: The supplier orders block each other
service: inventory
status: active
updated: 2026-09-17
---

## Symptoms

- inventory logs `deadlock detected` while the supplier orders are being created.
- Only some supplier orders fail. The purchases of the customers are not affected.
- It happens when two orders for the same supplier start at the same time.

## What to do

1. Check that the message is `deadlock detected`. A `lock timeout` is another problem.
2. Find the two orders in the supplier portal. The database cancels one of them, and the other one is correct.
3. Create the cancelled order again, at least ten minutes later.
4. Tell the purchasing team the number of the new order.

## What not to do

- Do not create both orders again. The supplier would send the units twice.
- Do not stop the stock count. It does not use the table of supplier orders.

## Who to contact

The purchasing team, in `#purchasing`. The inventory team only needs to know if it happens more than three times in a week.
