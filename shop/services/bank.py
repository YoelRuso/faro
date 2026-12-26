"""Simulated bank: accepts any debit after a delay."""

import asyncio
from pathlib import Path

from fastapi import FastAPI

NORMAL_SECONDS = 0.1
SLOW_SECONDS = 30
# While this file exists, the bank is slow. The lab creates and deletes it, so
# the bank changes speed without a restart, which would leave false clues.
SLOW_FILE = Path("/tmp/slow")

app = FastAPI(title="bank")


@app.post("/debits")
async def debit():
    # Waiting with `await` does not use a thread, so any number can wait at once.
    await asyncio.sleep(SLOW_SECONDS if SLOW_FILE.exists() else NORMAL_SECONDS)
    return {"status": "accepted"}
