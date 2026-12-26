"""Inventory: knows which products exist and reserves units."""

import os
from contextlib import asynccontextmanager

import telemetry
from fastapi import FastAPI, HTTPException
from psycopg_pool import ConnectionPool
from pydantic import BaseModel, Field

# A pool is a set of open connections shared by all requests.
# When every connection is busy, the next request waits for a free one.
pool = ConnectionPool(
    os.environ["DATABASE_URL"],
    min_size=1,
    max_size=int(os.environ["DB_MAX_CONNECTIONS"]),
    open=False,
)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Open the pool when the service starts and close it on shutdown."""
    pool.open(wait=True)
    yield
    pool.close()


app = FastAPI(title="inventory", lifespan=lifespan)
telemetry.setup(
    app,
    # How many requests are waiting for a free connection right now.
    extra_metrics=lambda: {
        "db_requests_waiting": pool.get_stats().get("requests_waiting", 0)
    },
)


class Reservation(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


@app.post("/reservations")
def reserve(reservation: Reservation):
    with pool.connection() as connection:
        # Checking and subtracting in a single statement prevents two
        # simultaneous purchases from both taking the last unit.
        row = connection.execute(
            """
            UPDATE products SET stock = stock - %(quantity)s
            WHERE id = %(product_id)s AND stock >= %(quantity)s
            RETURNING price_cents
            """,
            reservation.model_dump(),
        ).fetchone()

    if row is None:
        telemetry.log("WARNING", "Not enough units", **reservation.model_dump())
        raise HTTPException(409, "Not enough units of that product")
    return {"amount_cents": row[0] * reservation.quantity}
