"""Simulated bank: accepts any debit after a delay, unless it is down."""

import asyncio
from pathlib import Path

from fastapi import FastAPI, HTTPException

NORMAL_SECONDS = 0.1
SLOW_SECONDS = 30
# While one of these files exists, the bank is slow or down. The lab creates and
# deletes them, so the bank changes without a restart, which would leave false clues.
SLOW_FILE = Path("/tmp/slow")
DOWN_FILE = Path("/tmp/down")

app = FastAPI(title="bank")


@app.post("/debits")
async def debit():
    if DOWN_FILE.exists():
        raise HTTPException(503, "Service unavailable")
    # Waiting with `await` does not use a thread, so any number can wait at once.
    await asyncio.sleep(SLOW_SECONDS if SLOW_FILE.exists() else NORMAL_SECONDS)
    return {"status": "accepted"}
