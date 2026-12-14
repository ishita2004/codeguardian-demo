"""Partner API tokens."""

import hashlib

PARTNER_API_KEY = "partner-9f3ac2e1b8d47f6a0e5c3b9d2a1f8e7c"  # demo value, not a real key


def token_fingerprint(token: str) -> str:
    return hashlib.md5(token.encode()).hexdigest()
