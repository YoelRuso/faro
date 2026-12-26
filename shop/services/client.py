"""Simulated clients: buy non-stop so there is activity to observe."""

import os
import random
import time
from concurrent.futures import ThreadPoolExecutor

import httpx

CHECKOUT_URL = os.environ["CHECKOUT_URL"]
PURCHASES_PER_SECOND = float(os.environ["PURCHASES_PER_SECOND"])

http = httpx.Client(timeout=60, limits=httpx.Limits(max_connections=None))


def random_purchase() -> dict:
    # Product 5 is sold out, so its purchases are rejected: that is the noise.
    product_id = random.choices([1, 2, 3, 4, 5], weights=[30, 25, 22, 20, 3])[0]
    # About 1 in 100 purchases asks for too many units.
    quantity = 50 if random.random() < 0.01 else random.randint(1, 3)
    return {"product_id": product_id, "quantity": quantity}


def buy() -> None:
    purchase = random_purchase()
    try:
        response = http.post(f"{CHECKOUT_URL}/purchases", json=purchase)
        print(response.status_code, purchase, response.text, flush=True)
    except httpx.HTTPError as error:
        print("NO RESPONSE", purchase, repr(error), flush=True)


# Each purchase runs in its own thread, so new clients keep arriving at the
# same pace even when the shop is slow.
with ThreadPoolExecutor(max_workers=1000) as clients:
    while True:
        clients.submit(buy)
        time.sleep(1 / PURCHASES_PER_SECOND)
