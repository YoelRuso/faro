"""Inventory: knows which products exist and reserves units."""

import logging
import os
import time
from contextlib import asynccontextmanager

import telemetry
from fastapi import FastAPI, HTTPException
from psycopg_pool import ConnectionPool
from pydantic import BaseModel, Field
from threads import many_threads

RESERVATION_SECONDS = 0.2  # simulates the work of a real reservation
# How long a reservation waits for a product that another transaction has locked.
LOCK_TIMEOUT_MS = 2000

# A pool is a set of open connections shared by all requests.
# When every connection is busy, the next request waits for a free one.
pool = ConnectionPool(
    os.environ["DATABASE_URL"],
    min_size=1,
    max_size=int(os.environ["DB_MAX_CONNECTIONS"]),
    kwargs={"options": f"-c lock_timeout={LOCK_TIMEOUT_MS}"},
    open=False,
)


class ConnectionFailures(logging.Handler):
    """Copies to our logs each failed attempt of the pool to open a connection.

    The pool retries in the background and only tells it through `logging`.
    """

    def emit(self, record: logging.LogRecord) -> None:
        if record.getMessage().startswith("error connecting"):
            telemetry.log("ERROR", "Could not connect to the database")


logging.getLogger("psycopg.pool").addHandler(ConnectionFailures())


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Open the pool when the service starts and close it on shutdown."""
    pool.open(wait=True)
    async with many_threads(app):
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
        # Wait before the UPDATE: it locks the product until the end, and
        # waiting afterwards would block other purchases of the same product.
        time.sleep(RESERVATION_SECONDS)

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
