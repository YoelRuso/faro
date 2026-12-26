"""Payments: validates the amount and charges it through the bank."""

import os

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

BANK_URL = os.environ["BANK_URL"]
BANK_TIMEOUT = 60  # seconds

app = FastAPI(title="payments")


class Charge(BaseModel):
    amount_cents: int


@app.post("/charges")
def create_charge(charge: Charge):
    if charge.amount_cents <= 0:
        raise HTTPException(400, "Amount must be greater than zero")

    try:
        response = httpx.post(
            f"{BANK_URL}/debits", json=charge.model_dump(), timeout=BANK_TIMEOUT
        )
        response.raise_for_status()
    except httpx.HTTPError as error:
        raise HTTPException(502, "The bank did not complete the charge") from error
    return {"status": "charged"}
