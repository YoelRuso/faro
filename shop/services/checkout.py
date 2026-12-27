"""Checkout: receives the purchase and coordinates inventory and payments."""

import os

import httpx
import telemetry
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from threads import many_threads

INVENTORY_URL = os.environ["INVENTORY_URL"]
PAYMENTS_URL = os.environ["PAYMENTS_URL"]
# Seconds to wait for each service before giving up. The short-timeout fault lowers it.
TIMEOUT = float(os.environ.get("TIMEOUT_SECONDS", "5"))

# A shared client reuses connections instead of opening one per request.
http = httpx.Client(timeout=TIMEOUT, limits=httpx.Limits(max_connections=None))

app = FastAPI(title="checkout", lifespan=many_threads)
telemetry.setup(app)


class Purchase(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=10)  # outside 1-10, FastAPI returns 422


def failure(status: int, message: str) -> HTTPException:
    """Log a failure and build the error the client will receive."""
    telemetry.log("ERROR", message)
    return HTTPException(status, message)


def call(service: str, url: str, payload: dict) -> httpx.Response:
    """Call another service and turn its failures into a checkout error."""
    # The id travels in a header so the other service logs the same one.
    headers = {"X-Request-ID": telemetry.request_id.get()}
    try:
        response = http.post(url, json=payload, headers=headers)
    except httpx.TimeoutException as error:
        raise failure(504, f"{service} did not respond within {TIMEOUT:g} s") from error
    except httpx.HTTPError as error:
        raise failure(502, f"Could not connect to {service}") from error

    # 409 is an expected rejection, so the endpoint decides what to do with it.
    if response.is_error and response.status_code != 409:
        raise failure(502, f"{service} returned {response.status_code}")
    return response


@app.post("/purchases")
def create_purchase(purchase: Purchase):
    telemetry.log("INFO", "Purchase started", **purchase.model_dump())

    reservation = call(
        "inventory", f"{INVENTORY_URL}/reservations", purchase.model_dump()
    )
    if reservation.status_code == 409:
        # Expected rejection: the shop works, there are just no units left.
        raise HTTPException(409, "Not enough stock")

    call("payments", f"{PAYMENTS_URL}/charges", reservation.json())
    return {"status": "purchased", **reservation.json()}
