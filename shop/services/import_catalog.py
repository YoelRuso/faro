"""Batch job: reads new prices as JSON from stdin and saves them.

It does not check the prices. That missing validation is what makes the
bad-catalog fault possible.
"""

import json
import os
import sys

import psycopg
import telemetry

# {"product id": price in cents}
prices: dict[str, int] = json.load(sys.stdin)

with psycopg.connect(os.environ["DATABASE_URL"]) as connection:
    for product_id, price_cents in prices.items():
        connection.execute(
            "UPDATE products SET price_cents = %s WHERE id = %s",
            (price_cents, int(product_id)),
        )

telemetry.log("INFO", f"Catalog updated: {len(prices)} products")
