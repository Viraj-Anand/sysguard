import pytest

from sysguard.proc import parse_loadavg, parse_meminfo

GOOD = "0.1 0.2 0.3 1/5 7"


def test_valid_loadavg_still_parses():
    r = parse_loadavg(GOOD)
    assert r["runnable"] == 1 and r["total"] == 5 and r["last_pid"] == 7


@pytest.mark.parametrize("text", [
    "0.1 0.2 0.3 -1/-5 -7",
    "0.1 0.2 0.3 -1/5 7",
    "0.1 0.2 0.3 1/-5 7",
    "0.1 0.2 0.3 1/5 -7",
    "0.1 0.2 0.3 1_0/5 7",
    "0.1 0.2 0.3 1/5 1_0",
    "0.1 0.2 0.3 \u0663/5 7",
    "1_0 0.2 0.3 1/5 7",
    "\u0661.0 0.2 0.3 1/5 7",
])
def test_loadavg_rejects_bad(text):
    assert parse_loadavg(text) == {}


@pytest.mark.parametrize("value", ["1_000 kB", "\u0663 kB", "-5 kB", "+5 kB"])
def test_meminfo_skips_bad(value):
    assert parse_meminfo(f"MemTotal: {value}\nMemFree: 10 kB\n") == {"MemFree": 10}
