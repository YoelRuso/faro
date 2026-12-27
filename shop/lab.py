"""Breaks the shop on purpose and repairs it.

    python3 lab.py small-pool          fault A: inventory runs out of connections
    python3 lab.py slow-bank           fault B: the bank is slow, plus a false clue
    python3 lab.py bad-catalog         fault C: some prices are negative
    python3 lab.py amount-limit        fault D: payments rejects the large amounts
    python3 lab.py wrong-bank-url      fault E: payments cannot find the bank
    python3 lab.py database-down       fault F: the database stops suddenly
    python3 lab.py bank-down           fault G: the bank answers with errors
    python3 lab.py short-timeout       fault H: checkout gives up, plus a false clue
    python3 lab.py read-only-database  fault I: the database rejects every change
    python3 lab.py stuck-stock-count   fault J: a stuck job keeps product 1 locked
    python3 lab.py repair              back to normal
"""

import json
import subprocess
import sys
import time
from pathlib import Path

SHOP = Path(__file__).parent
# Some faults first leave a harmless clue, and break the shop this much later.
LEAD_SECONDS = {"slow-bank": 30, "short-timeout": 30, "stuck-stock-count": 60}

GOOD_PRICES = {1: 2000, 2: 900, 3: 4500, 4: 300, 5: 1200}
BAD_PRICES = GOOD_PRICES | {2: -900, 4: -300}


def compose(*arguments: str, stdin: str | None = None) -> None:
    subprocess.run(
        ["docker", "compose", *arguments], cwd=SHOP, input=stdin, text=True, check=True
    )


def deploy(service: str, fault: str | None = None) -> None:
    """Recreate one service, optionally with the settings of a fault."""
    files = ["-f", "compose.yaml"]
    if fault:
        files += ["-f", f"faults/{fault}.yaml"]
    compose(*files, "up", "-d", "--no-deps", service)


def set_read_only(value: str) -> None:
    """Change whether the database accepts changes, also for the open connections."""
    change = f"ALTER SYSTEM SET default_transaction_read_only = {value}"
    psql = ["psql", "-U", "shop", "-c", change, "-c", "SELECT pg_reload_conf()"]
    compose("exec", "-T", "db", *psql)


def import_catalog(prices: dict[int, int]) -> None:
    command = ["python", "import_catalog.py"]
    compose("exec", "-T", "inventory", *command, stdin=json.dumps(prices))


def small_pool() -> None:
    deploy("inventory", "small-pool")


def slow_bank() -> None:
    deploy("inventory", "decoy-deployment")
    time.sleep(LEAD_SECONDS["slow-bank"])
    # Not a deployment: a restart would leave connection errors in the logs.
    compose("exec", "-T", "bank", "touch", "/tmp/slow")


def bad_catalog() -> None:
    import_catalog(BAD_PRICES)


def amount_limit() -> None:
    deploy("payments", "amount-limit")


def wrong_bank_url() -> None:
    deploy("payments", "wrong-bank-url")


def database_down() -> None:
    # kill, not stop: a clean shutdown would announce itself in the errors.
    compose("kill", "db")


def bank_down() -> None:
    compose("exec", "-T", "bank", "touch", "/tmp/down")


def short_timeout() -> None:
    deploy("inventory", "decoy-deployment")
    time.sleep(LEAD_SECONDS["short-timeout"])
    deploy("checkout", "short-timeout")


def read_only_database() -> None:
    set_read_only("on")


def stuck_stock_count() -> None:
    # A first count that ends well shows that the second one does not.
    compose("exec", "-T", "inventory", "python", "stock_count.py")
    time.sleep(LEAD_SECONDS["stuck-stock-count"])
    compose("exec", "-T", "inventory", "touch", "/tmp/stuck")
    compose("exec", "-d", "inventory", "python", "stock_count.py")


def repair() -> None:
    compose("up", "-d", "--wait", "db")
    set_read_only("off")
    compose("exec", "-T", "inventory", "rm", "-f", "/tmp/stuck")
    compose("exec", "-T", "bank", "rm", "-f", "/tmp/slow", "/tmp/down")
    deploy("payments")
    deploy("inventory")
    deploy("checkout")
    import_catalog(GOOD_PRICES)


ACTIONS = {
    "small-pool": small_pool,
    "slow-bank": slow_bank,
    "bad-catalog": bad_catalog,
    "amount-limit": amount_limit,
    "wrong-bank-url": wrong_bank_url,
    "database-down": database_down,
    "bank-down": bank_down,
    "short-timeout": short_timeout,
    "read-only-database": read_only_database,
    "stuck-stock-count": stuck_stock_count,
    "repair": repair,
}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ACTIONS:
        sys.exit(__doc__)
    ACTIONS[sys.argv[1]]()
