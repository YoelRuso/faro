---
title: The catalog import stops halfway
service: inventory
status: active
updated: 2026-10-21
---

## Symptoms

- The last `Catalog updated` message shows fewer products than the catalog has.
- The prices that are missing from the import keep their old value, so customers see old and new prices mixed.
- Purchases work. The complaints come from customers and from the purchasing team.

## What to do

1. Compare the number of products in the message with the number in the file of the supplier. If they match, this is another problem.
2. Ask the purchasing team to send the whole file again.
3. Run the import again. It is safe to repeat it.
4. Send the purchasing team the list of orders with an old price.

## What not to do

- Do not import only the missing products. The supplier rejects files that are split.
- Do not correct the prices by hand. The next import would overwrite them.

## Who to contact

The purchasing team, in `#purchasing`. They have the contact of each supplier.
