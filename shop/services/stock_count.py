"""Batch job: counts the units of every product, one product at a time.

It locks each product while it counts, so nobody can buy it in the meantime.
While STUCK_FILE exists, the job never gets past the first product: that is the
stuck-stock-count fault.
"""

import os
import time
from pathlib import Path

import psycopg
import telemetry

COUNT_SECONDS = 0.05  # simulates the work of counting one product
STUCK_FILE = Path("/tmp/stuck")

telemetry.log("INFO", "Stock count started")

with psycopg.connect(os.environ["DATABASE_URL"], autocommit=True) as connection:
    rows = connection.execute("SELECT id FROM products ORDER BY id").fetchall()
    for (product_id,) in rows:
        # The lock lasts until the transaction ends, when this block closes.
        with connection.transaction():
            connection.execute(
                "SELECT stock FROM products WHERE id = %s FOR UPDATE", (product_id,)
            )
            time.sleep(COUNT_SECONDS)
            while STUCK_FILE.exists():
                time.sleep(1)

telemetry.log("INFO", f"Stock count finished: {len(rows)} products")
