"""Simulated bank: accepts any debit after a short delay."""

import os
import time

from fastapi import FastAPI

LATENCY_SECONDS = float(os.environ["LATENCY_SECONDS"])

app = FastAPI(title="bank")


@app.post("/debits")
def debit():
    time.sleep(LATENCY_SECONDS)
    return {"status": "accepted"}
