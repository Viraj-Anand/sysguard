import math

import pytest

from sysguard.checks import evaluate_load, evaluate_memory

BAD = [math.nan, math.inf, -math.inf, -5]


@pytest.mark.parametrize("bad", BAD)
def test_memory_bad_available_is_unknown(bad):
    assert evaluate_memory({"MemTotal": 100, "MemAvailable": bad}).severity == "unknown"


@pytest.mark.parametrize("bad", BAD)
def test_memory_bad_total_is_unknown(bad):
    assert evaluate_memory({"MemTotal": bad, "MemAvailable": 50}).severity == "unknown"


def test_memory_valid_still_ok():
    assert evaluate_memory({"MemTotal": 100, "MemAvailable": 50}).severity == "ok"


@pytest.mark.parametrize("bad", [math.nan, math.inf, -math.inf])
def test_load_nonfinite_cpu_count_is_unknown(bad):
    assert evaluate_load({"one": 1.0}, bad).severity == "unknown"


def test_load_valid_still_ok():
    assert evaluate_load({"one": 1.0}, 4).severity == "ok"
