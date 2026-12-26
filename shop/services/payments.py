"""Payments: validates the amount and charges it through the bank."""

import os
import time

import httpx
import telemetry
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from threads import many_threads

BANK_URL = os.environ["BANK_URL"]
BANK_TIMEOUT = 60  # seconds

http = httpx.Client(timeout=BANK_TIMEOUT, limits=httpx.Limits(max_connections=None))

app = FastAPI(title="payments", lifespan=many_threads)
telemetry.setup(app)


class Charge(BaseModel):
    amount_cents: int


@app.post("/charges")
def create_charge(charge: Charge):
    if charge.amount_cents <= 0:
        telemetry.log("WARNING", "Charge rejected: invalid amount", **charge.model_dump())
        raise HTTPException(400, "Amount must be greater than zero")

    start = time.perf_counter()
    try:
        response = http.post(f"{BANK_URL}/debits", json=charge.model_dump())
        response.raise_for_status()
    except httpx.HTTPError as error:
        telemetry.log("ERROR", f"Bank request failed: {error!r}")
        raise HTTPException(502, "The bank did not complete the charge") from error

    duration = round((time.perf_counter() - start) * 1000)
    telemetry.log("INFO", "Bank accepted the charge", duration_ms=duration)
    return {"status": "charged"}
