"""Checkout: receives the purchase and coordinates inventory and payments."""

import os

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

INVENTORY_URL = os.environ["INVENTORY_URL"]
PAYMENTS_URL = os.environ["PAYMENTS_URL"]
TIMEOUT = 5  # seconds to wait for each service before giving up

app = FastAPI(title="checkout")


class Purchase(BaseModel):
    product_id: int
    quantity: int = Field(gt=0, le=10)  # outside 1-10, FastAPI returns 422


def call(service: str, url: str, payload: dict) -> httpx.Response:
    """Call another service and turn its failures into a checkout error."""
    try:
        return httpx.post(url, json=payload, timeout=TIMEOUT)
    except httpx.TimeoutException as error:
        raise HTTPException(
            504, f"{service} did not respond within {TIMEOUT} s"
        ) from error
    except httpx.HTTPError as error:
        raise HTTPException(502, f"Could not connect to {service}") from error


@app.post("/purchases")
def create_purchase(purchase: Purchase):
    reservation = call(
        "inventory", f"{INVENTORY_URL}/reservations", purchase.model_dump()
    )
    if reservation.status_code == 409:
        # Expected rejection: the shop works, there are just no units left.
        raise HTTPException(409, "Not enough stock")
    if reservation.is_error:
        raise HTTPException(502, f"inventory returned {reservation.status_code}")

    charge = call("payments", f"{PAYMENTS_URL}/charges", reservation.json())
    if charge.is_error:
        raise HTTPException(502, f"payments returned {charge.status_code}")

    return {"status": "purchased", **reservation.json()}
