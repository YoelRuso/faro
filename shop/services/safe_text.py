"""Decides which texts from a request can be copied into the logs.

Anyone can send any address, method or header, and the on-call agent reads the
logs. So nothing is copied just because it does not look dangerous: a value is
copied only if it has the expected form.
"""

UNKNOWN_PATH = "unknown path"
UNKNOWN_METHOD = "unknown method"
METHODS = {"GET", "POST", "PUT", "PATCH", "DELETE", "HEAD", "OPTIONS"}


def is_request_id(value: str | None) -> bool:
    """Tell whether a value has the form of our ids: 8 characters from 0-9 and a-f."""
    return bool(value and len(value) == 8 and all(c in "0123456789abcdef" for c in value))


def path_for_log(path: str, known_paths: set[str]) -> str:
    """Return the path if the service has it, and UNKNOWN_PATH if not."""
    return path if path in known_paths else UNKNOWN_PATH


def method_for_log(method: str) -> str:
    """Return the method if it is in METHODS, and UNKNOWN_METHOD if not."""
    return method if method in METHODS else UNKNOWN_METHOD
