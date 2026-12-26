"""Simulated client: buys non-stop so there is activity to observe."""

import os
import random
import time

import httpx

CHECKOUT_URL = os.environ["CHECKOUT_URL"]
PAUSE_SECONDS = float(os.environ["PAUSE_SECONDS"])

while True:
    purchase = {"product_id": random.randint(1, 5), "quantity": random.randint(1, 3)}
    try:
        response = httpx.post(f"{CHECKOUT_URL}/purchases", json=purchase, timeout=60)
        print(response.status_code, purchase, response.json(), flush=True)
    except httpx.HTTPError as error:
        print("NO RESPONSE", purchase, repr(error), flush=True)
    time.sleep(PAUSE_SECONDS)
