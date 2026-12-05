"""Secret redaction utilities ensuring tokens never leak into UI, exports, or logs."""

from __future__ import annotations

import re
from collections.abc import Mapping

_SENSITIVE_KEYWORDS = (
    "key",
    "token",
    "secret",
    "password",
    "passwd",
    "auth",
    "credential",
    "cookie",
    "bearer",
    "dsn",
)

_TOKEN_PATTERN = re.compile(
    r"\b(?:sk-proj-[A-Za-z0-9_-]{12,}|sk-[A-Za-z0-9_-]{16,}|xai-[A-Za-z0-9_-]{16,}|"
    r"gh[pousr]_[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{16})\b"
)


def is_sensitive_key(key: str) -> bool:
    """Return True if an environment variable name likely holds a credential."""
    lower = key.strip().lower()
    return any(marker in lower for marker in _SENSITIVE_KEYWORDS)


def mask_value(value: str, keep: int = 3) -> str:
    """Mask ``value`` cleanly while hinting length or boundary chars."""
    text = value.strip()
    if not text:
        return "****"
    if text.startswith("<") and text.endswith(">"):
        return text
    if len(text) <= keep * 2 + 2:
        return "****"
    return f"{text[:keep]}...{text[-keep:]}"


def redact_text(text: str) -> str:
    """Mask recognizable token patterns inside arbitrary prose or config snippets."""
    return _TOKEN_PATTERN.sub(lambda match: mask_value(match.group(0)), text)


def redact_env(env: Mapping[str, str]) -> dict[str, str]:
    """Return a copy of ``env`` with sensitive keys and token values masked."""
    cleaned: dict[str, str] = {}
    for key, val in env.items():
        str_val = str(val)
        if is_sensitive_key(key):
            cleaned[key] = mask_value(str_val)
        else:
            cleaned[key] = redact_text(str_val)
    return cleaned
