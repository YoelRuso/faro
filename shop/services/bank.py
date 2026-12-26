"""Simulated bank: accepts any debit after a delay."""

import asyncio
import os

from fastapi import FastAPI

LATENCY_SECONDS = float(os.environ["LATENCY_SECONDS"])

app = FastAPI(title="bank")


@app.post("/debits")
async def debit():
    # Waiting with `await` does not use a thread, so any number can wait at once.
    await asyncio.sleep(LATENCY_SECONDS)
    return {"status": "accepted"}
