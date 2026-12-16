#!/usr/bin/env python3
"""Bearer-token resolution for the Hochfrequenz AHB API.

The API moved behind an OAuth-protected gateway (auth.hochfrequenz.de, audience
https://ahb-tabellen.hochfrequenz.app/mcp) and now answers 401 "Missing bearer
token" to unauthenticated requests.

Token lookup order:
  1. $AHB_API_TOKEN
  2. $AHB_TOKEN_FILE
  3. <workspace>/ahb.token.txt          (ignored via the *.token.txt gitignore rule)
  4. <workspace>/.ahb.token.txt

The file may contain either the bare JWT or a whole `Authorization: Bearer ...`
header line; surrounding whitespace/quotes are stripped.
"""

from __future__ import annotations

import os
from pathlib import Path

WORKSPACE_ROOT = Path(__file__).parent.parent
TOKEN_FILE_NAMES = ("ahb.token.txt", ".ahb.token.txt")
ENV_VARS = ("AHB_API_TOKEN", "AHB_TOKEN_FILE")


def token_file_candidates() -> list[Path]:
    candidates: list[Path] = []
    explicit = os.environ.get("AHB_TOKEN_FILE")
    if explicit:
        candidates.append(Path(explicit).expanduser())
    candidates.extend(WORKSPACE_ROOT / name for name in TOKEN_FILE_NAMES)
    return candidates


def _clean(raw: str) -> str | None:
    value = raw.strip().strip('"').strip("'")
    if not value:
        return None
    if value.lower().startswith("authorization:"):
        value = value.split(":", 1)[1].strip()
    if value.lower().startswith("bearer "):
        value = value[7:].strip()
    return value or None


def get_token() -> str | None:
    """Return a bearer token, or None when none is configured."""
    env = os.environ.get("AHB_API_TOKEN")
    if env:
        return _clean(env)
    for path in token_file_candidates():
        if path.is_file():
            return _clean(path.read_text(encoding="utf-8"))
    return None


# Cloudflare rejects the default "Python-urllib/x.y" agent with error 1010,
# even when the bearer token is valid.
DEFAULT_USER_AGENT = "curl/8.7.1"


def auth_headers() -> dict[str, str]:
    headers = {
        "User-Agent": DEFAULT_USER_AGENT,
        "Accept": "application/json",
    }
    token = get_token()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def where_from() -> str:
    """Describe the token source for diagnostics (never returns the token)."""
    if os.environ.get("AHB_API_TOKEN"):
        return "$AHB_API_TOKEN"
    for path in token_file_candidates():
        if path.is_file():
            return str(path)
    return "none"
