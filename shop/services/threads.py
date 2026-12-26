"""Lets a service handle many slow requests at the same time."""

from contextlib import asynccontextmanager

from anyio.to_thread import current_default_thread_limiter
from fastapi import FastAPI

MAX_THREADS = 500


@asynccontextmanager
async def many_threads(app: FastAPI):
    """Raise the thread limit when the service starts.

    FastAPI runs each normal `def` endpoint in a thread, 40 at most by default.
    With slow requests, that limit would be reached before the failures we
    want to study.
    """
    current_default_thread_limiter().total_tokens = MAX_THREADS
    yield
