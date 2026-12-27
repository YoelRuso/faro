"""Telemetry: writes the logs, metrics and deployments of each service.

Each file holds one JSON event per line, and all services share the files.
"""

import json
import math
import os
import time
from collections.abc import Callable
from contextvars import ContextVar
from datetime import UTC, datetime
from pathlib import Path
from threading import Lock, Thread
from uuid import uuid4

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from safe_text import is_request_id, method_for_log, path_for_log

SERVICE = os.environ["SERVICE_NAME"]
VERSION = os.environ["VERSION"]
DEPLOY_MESSAGE = os.environ["DEPLOY_MESSAGE"]
METRICS_INTERVAL = float(os.environ.get("METRICS_INTERVAL_SECONDS", "10"))

LOGS = Path("/data/logs.jsonl")
METRICS = Path("/data/metrics.jsonl")
DEPLOYMENTS = Path("/data/deployments.jsonl")

# A ContextVar is like a global variable with a separate value per request,
# so simultaneous purchases never mix up their ids.
request_id: ContextVar[str | None] = ContextVar("request_id", default=None)

# (duration in ms, status code) of the requests since the last metrics summary.
finished_requests: list[tuple[int, int]] = []
finished_lock = Lock()


def write(file: Path, **fields) -> None:
    now = datetime.now(UTC).isoformat(timespec="milliseconds")
    with file.open("a") as output:
        output.write(json.dumps({"time": now, "service": SERVICE, **fields}) + "\n")


def log(level: str, message: str, **fields) -> None:
    write(LOGS, level=level, request_id=request_id.get(), message=message, **fields)


def record_deployment() -> None:
    """Record a deployment only if the version changed, not on every restart."""
    last_version = None
    if DEPLOYMENTS.exists():
        for line in DEPLOYMENTS.read_text().splitlines():
            deployment = json.loads(line)
            if deployment["service"] == SERVICE:
                last_version = deployment["version"]
    if last_version != VERSION:
        write(DEPLOYMENTS, version=VERSION, message=DEPLOY_MESSAGE)


def percentile_95(durations: list[int]) -> int | None:
    """Return the duration that 95% of the requests did not exceed."""
    if not durations:
        return None
    return sorted(durations)[math.ceil(len(durations) * 0.95) - 1]


def publish_metrics(extra_metrics: Callable[[], dict]) -> None:
    """Write a summary every METRICS_INTERVAL seconds, forever."""
    while True:
        time.sleep(METRICS_INTERVAL)
        with finished_lock:
            batch = finished_requests.copy()
            finished_requests.clear()
        write(
            METRICS,
            requests=len(batch),
            errors=sum(status >= 500 for _, status in batch),
            p95_ms=percentile_95([duration for duration, _ in batch]),
            **extra_metrics(),
        )


def setup(app: FastAPI, extra_metrics: Callable[[], dict] = dict) -> None:
    """Connect telemetry to a service. `extra_metrics` adds its own values."""
    record_deployment()
    # A daemon thread runs in the background and dies with the service.
    Thread(target=publish_metrics, args=(extra_metrics,), daemon=True).start()

    # A middleware wraps every request: it runs before and after the endpoint.
    @app.middleware("http")
    async def observe(request: Request, call_next):
        # Anyone can send this header: an id with another form is replaced.
        received_id = request.headers.get("X-Request-ID")
        request_id.set(received_id if is_request_id(received_id) else uuid4().hex[:8])
        start = time.perf_counter()
        status = 500  # stays 500 if the endpoint raises an unexpected error
        try:
            response = await call_next(request)
            status = response.status_code
            return response
        except Exception as error:
            log("ERROR", f"Unexpected error: {error!r}")
            # Raising it again would make uvicorn cut the connection, and another
            # purchase reusing it at that moment would fail for no real reason.
            return JSONResponse({"detail": "Internal server error"}, status)
        finally:
            duration = round((time.perf_counter() - start) * 1000)
            with finished_lock:
                finished_requests.append((duration, status))
            level = "ERROR" if status >= 500 else "WARNING" if status >= 400 else "INFO"
            method = method_for_log(request.method)
            path = path_for_log(request.url.path, {route.path for route in app.routes})
            log(
                level,
                f"{method} {path} returned {status}",
                duration_ms=duration,
            )
