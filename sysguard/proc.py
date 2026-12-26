"""Parsers for read-only Linux proc files."""

import math
import re

_UINT = re.compile(r"[0-9]+")


def _uint(token: str) -> int:
    """Parse a plain ASCII-digit non-negative integer (no sign, underscores)."""
    if not _UINT.fullmatch(token):
        raise ValueError(token)
    return int(token)


def _ascii_float(token: str) -> float:
    if not token.isascii() or "_" in token:
        raise ValueError(token)
    return float(token)


def parse_meminfo(text: str) -> dict[str, int]:
    """Return integer-valued /proc/meminfo fields, skipping malformed lines."""
    fields: dict[str, int] = {}
    for line in text.splitlines():
        key, sep, value = line.partition(":")
        if not sep:
            continue
        parts = value.split()
        if not parts:
            continue
        try:
            number = _uint(parts[0])
        except ValueError:
            continue
        if number < 0:
            continue
        fields[key.strip()] = number
    return fields


def parse_loadavg(text: str) -> dict[str, float | int]:
    """Parse /proc/loadavg into 1/5/15 minute averages and process counts."""
    parts = text.split()
    if len(parts) < 5:
        return {}
    try:
        runnable, total = (_uint(p) for p in parts[3].split("/"))
        windows = [_ascii_float(p) for p in parts[:3]]
        if any(not math.isfinite(w) or w < 0 for w in windows):
            return {}
        return {
            "one": windows[0], "five": windows[1], "fifteen": windows[2],
            "runnable": runnable, "total": total, "last_pid": _uint(parts[4]),
        }
    except (ValueError, TypeError):
        return {}
